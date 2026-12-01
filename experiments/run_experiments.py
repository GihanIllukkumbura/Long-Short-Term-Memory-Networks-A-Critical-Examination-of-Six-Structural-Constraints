"""Author-run diagnostics for the revised LSTM manuscript.

Tasks
-----
copy   : 10 random tokens, one delimiter, 50 blank delay steps (61 positions).
adding : two marked values in a sequence of length T; predict their sum.

The script writes one JSON record per seed and a summarised JSON file.  It is
intentionally dependency-light (PyTorch + NumPy only) and runs on CPU.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import time
from dataclasses import asdict, dataclass

import numpy as np
import torch
import torch.nn as nn

from models import (AddingRegressor, RecurrentClassifier, TCNClassifier,
                    TransformerClassifier)

torch.set_num_threads(max(1, min(4, os.cpu_count() or 1)))


# --------------------------------------------------------------------------- #
# Data
# --------------------------------------------------------------------------- #
COPY_VOCAB = 12          # tokens 0-9, blank=10, delimiter=11
COPY_BLANK = 10
COPY_DELIM = 11
COPY_N_CLASSES = 11      # blank + 10 tokens
COPY_TOKENS = 10
COPY_DELAY = 50
COPY_LEN = COPY_TOKENS + 1 + COPY_DELAY  # 61
COPY_TARGET_START = COPY_LEN - COPY_TOKENS  # 51


def make_copy_batch(batch: int, generator: torch.Generator):
    data = torch.randint(0, 10, (batch, COPY_TOKENS), generator=generator)
    inp = torch.full((batch, COPY_LEN), COPY_BLANK, dtype=torch.long)
    inp[:, :COPY_TOKENS] = data
    inp[:, COPY_TOKENS] = COPY_DELIM
    target = torch.full((batch, COPY_LEN), COPY_BLANK, dtype=torch.long)
    target[:, COPY_TARGET_START:] = data
    return inp, target


def make_adding_batch(batch: int, seq_len: int, generator: torch.Generator):
    values = torch.rand(batch, seq_len, generator=generator)
    marks = torch.zeros(batch, seq_len, dtype=torch.long)
    first = torch.randint(0, seq_len // 2, (batch,), generator=generator)
    second = torch.randint(seq_len // 2, seq_len, (batch,), generator=generator)
    rows = torch.arange(batch)
    marks[rows, first] = 1
    marks[rows, second] = 1
    x = torch.stack([values, marks.float()], dim=-1)
    y = values[rows, first] + values[rows, second]
    return x, y


# --------------------------------------------------------------------------- #
# Training / evaluation
# --------------------------------------------------------------------------- #
@dataclass
class RunConfig:
    task: str
    model: str
    hidden: int
    seed: int
    epochs: int
    batch_size: int
    lr: float
    train_size: int
    test_size: int
    seq_len: int = 0


def build_copy_model(name: str, hidden: int):
    if name in {"lstm", "gru"}:
        return RecurrentClassifier(COPY_VOCAB, hidden, COPY_N_CLASSES, cell=name)
    if name == "tcn":
        return TCNClassifier(COPY_VOCAB, channels=32, n_classes=COPY_N_CLASSES)
    if name == "transformer":
        return TransformerClassifier(COPY_VOCAB, d_model=64, n_classes=COPY_N_CLASSES,
                                     nhead=4, layers=2, ff=128)
    raise ValueError(name)


def build_adding_model(name: str, hidden: int):
    if name in {"lstm", "gru"}:
        return AddingRegressor(hidden, cell=name)
    raise ValueError(name)


def parameter_counts(model: nn.Module):
    total = sum(p.numel() for p in model.parameters() if p.requires_grad)
    recurrent = 0
    for module in model.modules():
        if isinstance(module, (nn.LSTM, nn.GRU)):
            recurrent += sum(p.numel() for p in module.parameters() if p.requires_grad)
    return int(total), int(recurrent)


def evaluate_copy(model, test_size: int, seed: int):
    model.eval()
    gen = torch.Generator().manual_seed(seed + 900_000)
    correct = total = 0
    recall_correct = recall_total = 0
    with torch.no_grad():
        for _ in range(0, test_size, 256):
            b = min(256, test_size - _)
            x, y = make_copy_batch(b, gen)
            pred = model(x).argmax(-1)
            correct += int((pred == y).sum())
            total += y.numel()
            recall_correct += int((pred[:, COPY_TARGET_START:] == y[:, COPY_TARGET_START:]).sum())
            recall_total += b * COPY_TOKENS
    return {
        "global_accuracy": 100.0 * correct / total,
        "copy_recall": 100.0 * recall_correct / recall_total,
    }


def evaluate_adding(model, seq_len: int, test_size: int, seed: int):
    model.eval()
    gen = torch.Generator().manual_seed(seed + 800_000)
    sq_err = 0.0
    n = 0
    with torch.no_grad():
        for start in range(0, test_size, 256):
            b = min(256, test_size - start)
            x, y = make_adding_batch(b, seq_len, gen)
            pred = model(x)
            sq_err += float(((pred - y) ** 2).sum())
            n += b
    return {"mse": sq_err / n}


def train_copy(cfg: RunConfig):
    torch.manual_seed(cfg.seed)
    np.random.seed(cfg.seed)
    model = build_copy_model(cfg.model, cfg.hidden)
    total_params, recurrent_params = parameter_counts(model)
    gen = torch.Generator().manual_seed(cfg.seed)
    opt = torch.optim.Adam(model.parameters(), lr=cfg.lr)
    loss_fn = nn.CrossEntropyLoss()
    t0 = time.time()
    for epoch in range(cfg.epochs):
        model.train()
        running = 0.0
        for start in range(0, cfg.train_size, cfg.batch_size):
            b = min(cfg.batch_size, cfg.train_size - start)
            x, y = make_copy_batch(b, gen)
            opt.zero_grad()
            logits = model(x)
            loss = loss_fn(logits.reshape(-1, COPY_N_CLASSES), y.reshape(-1))
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            running += float(loss.detach()) * b
        if (epoch + 1) % 10 == 0 or epoch == 0:
            metrics = evaluate_copy(model, 512, cfg.seed + epoch)
            print(f"  epoch {epoch+1:3d} loss={running/cfg.train_size:.3f} "
                  f"acc={metrics['global_accuracy']:.1f} recall={metrics['copy_recall']:.1f}",
                  flush=True)
    metrics = evaluate_copy(model, cfg.test_size, cfg.seed)
    runtime = time.time() - t0
    record = {
        **asdict(cfg),
        "total_params": total_params,
        "recurrent_params": recurrent_params,
        "runtime_seconds": runtime,
        **metrics,
    }
    return record


def train_adding(cfg: RunConfig):
    torch.manual_seed(cfg.seed)
    np.random.seed(cfg.seed)
    model = build_adding_model(cfg.model, cfg.hidden)
    total_params, recurrent_params = parameter_counts(model)
    gen = torch.Generator().manual_seed(cfg.seed)
    opt = torch.optim.Adam(model.parameters(), lr=cfg.lr)
    loss_fn = nn.MSELoss()
    t0 = time.time()
    for epoch in range(cfg.epochs):
        model.train()
        running = 0.0
        for start in range(0, cfg.train_size, cfg.batch_size):
            b = min(cfg.batch_size, cfg.train_size - start)
            x, y = make_adding_batch(b, cfg.seq_len, gen)
            opt.zero_grad()
            pred = model(x)
            loss = loss_fn(pred, y)
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            running += float(loss.detach()) * b
        if (epoch + 1) % 10 == 0 or epoch == 0:
            print(f"  epoch {epoch+1:3d} train_mse={running/cfg.train_size:.4f}", flush=True)
    metrics = evaluate_adding(model, cfg.seq_len, cfg.test_size, cfg.seed)
    runtime = time.time() - t0
    return {
        **asdict(cfg),
        "total_params": total_params,
        "recurrent_params": recurrent_params,
        "runtime_seconds": runtime,
        **metrics,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", choices=["copy", "adding"], required=True)
    ap.add_argument("--model", default="lstm")
    ap.add_argument("--hidden", type=int, default=128)
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--epochs", type=int, default=100)
    ap.add_argument("--batch-size", type=int, default=128)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--train-size", type=int, default=20_000)
    ap.add_argument("--test-size", type=int, default=2_000)
    ap.add_argument("--seq-len", type=int, default=750)
    ap.add_argument("--out", default="results")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    records = []
    for seed in range(1, args.seeds + 1):
        cfg = RunConfig(
            task=args.task, model=args.model, hidden=args.hidden, seed=seed,
            epochs=args.epochs, batch_size=args.batch_size, lr=args.lr,
            train_size=args.train_size, test_size=args.test_size,
            seq_len=COPY_LEN if args.task == "copy" else args.seq_len,
        )
        print(f"[{args.task}/{args.model}/H{args.hidden}/T{args.seq_len}/seed{seed}]",
              flush=True)
        rec = train_copy(cfg) if args.task == "copy" else train_adding(cfg)
        print(f"  -> {rec}", flush=True)
        records.append(rec)

    key = f"{args.task}_{args.model}_H{args.hidden}"
    if args.task == "adding":
        key += f"_T{args.seq_len}"
    with open(os.path.join(args.out, key + "_runs.json"), "w", encoding="utf-8") as fh:
        json.dump(records, fh, indent=2)

    if args.task == "copy":
        metric = "copy_recall"
        other = "global_accuracy"
    else:
        metric = "mse"
        other = "mse"
    vals = np.array([r[metric] for r in records], dtype=float)
    summary = {
        "task": args.task, "model": args.model, "hidden": args.hidden,
        "seq_len": args.seq_len, "seeds": args.seeds, "epochs": args.epochs,
        "metric": metric,
        "mean": float(vals.mean()), "sd": float(vals.std(ddof=1)) if len(vals) > 1 else 0.0,
        "min": float(vals.min()), "max": float(vals.max()),
        "global_accuracy_mean": float(np.mean([r[other] for r in records])),
        "global_accuracy_sd": float(np.std([r[other] for r in records], ddof=1)) if len(records) > 1 else 0.0,
        "global_accuracy_min": float(np.min([r[other] for r in records])),
        "global_accuracy_max": float(np.max([r[other] for r in records])),
        "total_params": records[0]["total_params"],
        "recurrent_params": records[0]["recurrent_params"],
        "runtime_seconds_total": float(sum(r["runtime_seconds"] for r in records)),
        "environment": {
            "python": platform.python_version(), "torch": torch.__version__,
            "platform": platform.platform(), "cpu_threads": torch.get_num_threads(),
        },
    }
    with open(os.path.join(args.out, key + "_summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)
    print("SUMMARY", json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
