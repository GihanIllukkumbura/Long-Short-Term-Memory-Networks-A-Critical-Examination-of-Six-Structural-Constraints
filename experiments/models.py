"""Sequence models used in the author-run diagnostics.

All models are deliberately small and are trained from scratch on CPU so that the
reported numbers can be reproduced without special hardware.
"""
from __future__ import annotations

import math

import torch
import torch.nn as nn


class RecurrentClassifier(nn.Module):
    """Embedding -> recurrent layer -> per-position classifier."""

    def __init__(self, vocab: int, hidden: int, n_classes: int, cell: str = "lstm",
                 one_hot: bool = True):
        super().__init__()
        self.one_hot = one_hot
        self.vocab = vocab
        if one_hot:
            input_size = vocab
        else:
            self.embedding = nn.Embedding(vocab, hidden)
            input_size = hidden
        if cell == "lstm":
            self.rnn = nn.LSTM(input_size, hidden, batch_first=True)
        elif cell == "gru":
            self.rnn = nn.GRU(input_size, hidden, batch_first=True)
        else:
            raise ValueError(cell)
        self.head = nn.Linear(hidden, n_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if self.one_hot:
            h = nn.functional.one_hot(x, self.vocab).float()
        else:
            h = self.embedding(x)
        h, _ = self.rnn(h)
        return self.head(h)


class CausalConvBlock(nn.Module):
    def __init__(self, channels: int, kernel: int, dilation: int, dropout: float = 0.1):
        super().__init__()
        self.pad = (kernel - 1) * dilation
        self.conv = nn.Conv1d(channels, channels, kernel, dilation=dilation)
        self.drop = nn.Dropout(dropout)
        self.relu = nn.ReLU()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, C, T); left-pad so that output t depends on inputs <= t
        y = nn.functional.pad(x, (self.pad, 0))
        y = self.conv(y)
        return self.relu(x + self.drop(y))


class TCNClassifier(nn.Module):
    """Small dilated causal TCN with a receptive field larger than 61 steps."""

    def __init__(self, vocab: int, channels: int, n_classes: int, levels: int = 5):
        super().__init__()
        self.embedding = nn.Embedding(vocab, channels)
        self.blocks = nn.ModuleList(
            [CausalConvBlock(channels, kernel=3, dilation=2**i) for i in range(levels)]
        )
        self.head = nn.Linear(channels, n_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.embedding(x).transpose(1, 2)  # (B, C, T)
        for block in self.blocks:
            h = block(h)
        h = h.transpose(1, 2)
        return self.head(h)


class PositionalEncoding(nn.Module):
    def __init__(self, d_model: int, max_len: int = 4096):
        super().__init__()
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
        div = torch.exp(torch.arange(0, d_model, 2).float() * (-math.log(10000.0) / d_model))
        pe[:, 0::2] = torch.sin(position * div)
        pe[:, 1::2] = torch.cos(position * div)
        self.register_buffer("pe", pe.unsqueeze(0))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.pe[:, : x.size(1)]


class TransformerClassifier(nn.Module):
    def __init__(self, vocab: int, d_model: int, n_classes: int, nhead: int = 4,
                 layers: int = 2, ff: int = 256, dropout: float = 0.1):
        super().__init__()
        self.embedding = nn.Embedding(vocab, d_model)
        self.pos = PositionalEncoding(d_model)
        layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=nhead, dim_feedforward=ff,
            dropout=dropout, batch_first=True, activation="gelu",
        )
        self.encoder = nn.TransformerEncoder(layer, num_layers=layers)
        self.head = nn.Linear(d_model, n_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.pos(self.embedding(x))
        # causal mask so that position t cannot see future positions
        t = h.size(1)
        mask = torch.triu(torch.ones(t, t, dtype=torch.bool), diagonal=1).to(h.device)
        h = self.encoder(h, mask=mask)
        return self.head(h)


class AddingRegressor(nn.Module):
    """Embedding-free recurrent/convolutional regressor for the adding problem."""

    def __init__(self, hidden: int, cell: str = "lstm"):
        super().__init__()
        if cell == "lstm":
            self.rnn = nn.LSTM(2, hidden, batch_first=True)
        elif cell == "gru":
            self.rnn = nn.GRU(2, hidden, batch_first=True)
        else:
            raise ValueError(cell)
        self.head = nn.Linear(hidden, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h, _ = self.rnn(x)
        # The target is a single scalar; use the final state only.
        return self.head(h[:, -1, :]).squeeze(-1)
