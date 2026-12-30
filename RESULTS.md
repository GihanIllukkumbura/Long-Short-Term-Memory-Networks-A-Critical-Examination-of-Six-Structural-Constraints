# Results

The review identified 22 primary studies and 25 supporting references. L4 was rated Critical, L1 Significant and L3 Moderate. Evidence was insufficient to rate L2, L5 and L6. The metric illusion (L4) is an evaluation risk across architectures. Near-chance recall after doubling LSTM width leaves the cause unresolved.

In Wallace et al. [23], the fall from 89.49% to 0.03% was measured on entailment examples only. These are accuracy values. They do not establish targeted attack success or satisfy C5. The published Long Range Arena scores compare S4 with the Transformer only.

The diagnostic tables below are generated from the per-seed records in `experiments/results/` by `build_repo_assets.py`. Global accuracy and copy-segment recall are separate metrics; the null model for Copy Memory is 51/61 = 83.6% global accuracy with 0% recall. The constant-output baseline for the Adding Problem is 1/6 ≈ 0.167 MSE.

## Environment

- **python**: 3.12.9
- **torch**: 2.8.0+cpu
- **platform**: Windows-11-10.0.26300-SP0

## Copy Memory (delay D = 50; 61 positions; 5 seeds)

| Model | Total parameters | Global accuracy (%) | Copy-segment recall (%) |
| --- | ---: | ---: | ---: |
| LSTM (H=128) | 74,123 | 84.98 ± 0.37 (84.42–85.37) | 8.37 ± 2.28 (4.99–10.76) |
| LSTM (H=256) | 279,307 | 85.24 ± 0.02 (85.22–85.27) | 9.94 ± 0.12 (9.82–10.12) |
| GRU (H=128) | 55,947 | 85.00 ± 0.20 (84.75–85.28) | 8.53 ± 1.21 (6.97–10.20) |
| TCN (32 ch, 5 levels) | 16,267 | 100.00 ± 0.00 (100.00–100.00) | 100.00 ± 0.00 (100.00–100.00) |
| Transformer (d=64) | 68,427 | 100.00 ± 0.00 (100.00–100.00) | 100.00 ± 0.00 (100.00–100.00) |

The null model scores 83.6% global accuracy with 0% recall. Both recurrent models sit within roughly 1.5 percentage points of that null while recovering only 8–10% of the target tokens. The TCN and the causal Transformer reach 100% copy-segment recall on the same data, so the task is learnable at this scale; the recurrent failure is not a property of the task or the training budget alone.

## Adding Problem (3 seeds up to T = 400; 1 seed at T = 750)

| T | Model | Seeds | Test MSE |
| ---: | --- | ---: | ---: |
| 50 | LSTM (H=128) | 3 | 0.0012 ± 0.0001 (0.0011–0.0013) |
| 100 | LSTM (H=128) | 3 | 0.0598 ± 0.0859 (0.0004–0.1583) |
| 200 | LSTM (H=128) | 3 | 0.1122 ± 0.0901 (0.0085–0.1711) |
| 400 | LSTM (H=128) | 3 | 0.1675 ± 0.0032 (0.1644–0.1708) |
| 750 | LSTM (H=128) | 1 | 0.1618 (single run) |
| 750 | GRU (H=128) | 1 | 0.0022 (single run) |

The LSTM solves T = 50 (MSE 0.0012) but degrades sharply with length. At T = 400 the mean (0.1675) is at the constant-output baseline (0.1667), and the single T = 750 run is 0.1618. The spread at T = 100 and T = 200 shows that intermediate-length success is seed-dependent. A GRU with the same budget reaches 0.0022 at T = 750, so the long-length LSTM failure is not explained by the CPU budget alone; it is specific to this LSTM configuration.

## Parameter counts

| Model | Recurrent-layer parameters | Total parameters |
| --- | ---: | ---: |
| LSTM H=128 (Copy, I=12) | 72,704 | 74,123 |
| LSTM H=256 (Copy, I=12) | 276,480 | 279,307 |
| GRU H=128 (Copy, I=12) | 54,528 | 55,947 |
| TCN 32 ch, 5 levels | — | 16,267 |
| Transformer d=64 | — | 68,427 |
| LSTM H=128 (Adding, I=2) | 67,584 | 67,713 |
| GRU H=128 (Adding, I=2) | 50,688 | 50,817 |

Counts are emitted directly by the model code. The LSTM H=128 recurrent layer has 72,192 parameters analytically and 72,704 under PyTorch's two-bias convention; both conventions are reported rather than conflated.

## Files

- `data/summary.csv` — one row per configuration (mean, SD, min, max).
- `data/per_seed.csv` — one row per seed and configuration.
- `data/all_results.json` — summaries and raw per-seed records.
- `experiments/results/` — the source JSON files.
- `experiments/logs/` — console logs for every run.
- `figures/` — manuscript figures 1–11.
