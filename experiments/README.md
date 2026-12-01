# Author-run diagnostics

This directory contains the code, logs and per-seed records for the Copy Memory and Adding Problem
diagnostics reported in the manuscript. The generated result tables are in the repository root
([`RESULTS.md`](../RESULTS.md)).

## Tasks

* **Copy Memory** — 10 tokens from a vocabulary of 10, one delimiter and 50 blank delay steps
  (61 positions). The target is blank at positions 1–51 and the 10 memorised tokens at positions
  52–61. A model that always predicts blank scores 51/61 = 83.6% global accuracy with 0%
  copy-segment recall.
* **Adding Problem** — T values drawn uniformly from (0,1), with two marked positions (one in each
  half). The target is the sum of the two marked values. The constant prediction 1.0 has expected
  MSE 1/6 ≈ 0.167.

## Models

| Task | Model | Configuration |
| --- | --- | --- |
| Copy | LSTM | H = 128, one-hot input (I = 12) |
| Copy | LSTM | H = 256, one-hot input (I = 12) |
| Copy | GRU | H = 128, one-hot input (I = 12) |
| Copy | TCN | 32 channels, kernel 3, dilations 1–16 (five levels, receptive field 63) |
| Copy | Transformer | d = 64, 4 heads, 2 layers, feed-forward 128, causal mask |
| Adding | LSTM | H = 128, input dimension 2 |
| Adding | GRU | H = 128, input dimension 2 |

## Protocol

Copy Memory uses Adam with learning rate 1e-3, batch size 128, gradient clipping at norm 1.0,
40 epochs, 4,000 training and 2,000 test sequences, and seeds 1–5. Adding Problem uses the same
batch size, clipping and epoch count with 3,000 training and 1,000 test sequences, but a learning
rate of 2e-2: at 1e-3 the regression model stayed at the constant-output solution (MSE ≈ 1/6) for
40 epochs even at T = 50. The same higher rate is used at every length and both cells. Seeds 1–3
are used for T ≤ 400; T = 750 uses one seed because a single run costs about an hour on the
available CPU. Test metrics are from the final epoch. No early stopping or learning-rate schedule
is used.

All runs were performed on CPU with PyTorch 2.8.0+cpu, Python 3.12.9, Windows 11 and four PyTorch
threads.

## Reproducing

```powershell
cd experiments
pip install -r requirements.txt
.\run_all.ps1          # writes results/ and logs/
python make_figures.py # writes ../figures_revised/fig{3,5,6,7,8,9,10,11}_new.png
```

Or run a single configuration:

```powershell
python run_experiments.py --task copy --model lstm --hidden 128 --seeds 5 --epochs 40 --train-size 4000 --test-size 2000 --out results
python run_experiments.py --task adding --model lstm --hidden 128 --seeds 3 --epochs 40 --train-size 3000 --test-size 1000 --seq-len 750 --out results
```

## Outputs

* `results/<task>_<model>_H<hidden>[_T<length>]_runs.json` — one record per seed, including
  parameter counts, final test metrics and runtime.
* `results/<task>_<model>_H<hidden>[_T<length>]_summary.json` — mean, SD, minimum and maximum
  across seeds, plus the software environment.
* `logs/` — console output for each run.

## Scope

The diagnostics are deliberately small and CPU-only. They demonstrate mechanism and metric
behaviour; they are not a large-scale architecture benchmark, and no significance test across
architectures is claimed.
