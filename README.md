# Long Short-Term Memory Networks: A Critical Examination of Six Structural Constraints

This repository is the public record for the manuscript *Long Short-Term Memory Networks: A
Critical Examination of Six Structural Constraints*. It contains all eleven revised figures and their source code,
the experiment code, the per-seed result records, the console logs and the search protocol.

The paper presents a severity-ranked, provenance-aware taxonomy of six LSTM constraints and a
reproducible CPU diagnostic of two failures that are often described only qualitatively: the
Copy Memory task and the Adding Problem.

## Revised review (v1.1.0)

The review identified 22 primary studies and 25 supporting references. L4 was rated Critical, L1 Significant and L3 Moderate. Evidence was insufficient to rate L2, L5 and L6. The metric illusion (L4) is an evaluation risk across architectures. Near-chance recall after doubling LSTM width leaves the cause unresolved.

In Wallace et al. [23], the fall from 89.49% to 0.03% was measured on entailment examples only. These are accuracy values. They do not establish targeted attack success or satisfy C5. The published Long Range Arena scores compare S4 with the Transformer only.

For long-context retrieval, memory-augmented or state-space alternatives may warrant testing if task-specific retrieval falls short. High-stakes accountability calls for models with validated attribution methods.

## Key findings

### Copy Memory

Ten tokens, one delimiter and 50 blank delay steps (61 positions), five seeds per model. A model
that always predicts blank scores **83.6% global accuracy with 0% copy-segment recall**.

| Model | Parameters | Global accuracy (%) | Copy-segment recall (%) |
| --- | ---: | ---: | ---: |
| LSTM, H = 128 | 74,123 | 84.98 ± 0.37 | 8.37 ± 2.28 |
| LSTM, H = 256 | 279,307 | 85.24 ± 0.02 | 9.94 ± 0.12 |
| GRU, H = 128 | 55,947 | 85.00 ± 0.20 | 8.53 ± 1.21 |
| TCN, 32 channels, 5 levels | 16,267 | 100.00 | 100.00 |
| Transformer, d = 64 | 68,427 | 100.00 | 100.00 |

The recurrent models sit within about 1.5 percentage points of the null baseline on the aggregate
metric while recovering less than 10% of the target tokens. The TCN and the causal Transformer
solve the same task with fewer parameters than the H = 256 LSTM. This is the paper's central
metric-illusion result: high global accuracy is not evidence of sequence memory.

### Adding Problem

Three seeds for T ≤ 400 and one seed at T = 750. The constant-output baseline is 1/6 ≈ 0.167 MSE.

| T | Model | Test MSE |
| ---: | --- | ---: |
| 50 | LSTM, H = 128 | 0.0012 ± 0.0001 |
| 100 | LSTM, H = 128 | 0.0598 ± 0.0859 |
| 200 | LSTM, H = 128 | 0.1122 ± 0.0901 |
| 400 | LSTM, H = 128 | 0.1675 ± 0.0032 |
| 750 | LSTM, H = 128 | 0.1618 (one seed) |
| 750 | GRU, H = 128 | 0.0022 (one seed) |

The LSTM solves T = 50 but degrades sharply with length and is at the constant-output baseline by
T = 400. Intermediate-length performance is seed-dependent. The GRU control at T = 750 rules out a
purely budget-based explanation for the long-length LSTM failure: the same CPU budget is sufficient
for a related recurrent cell.

Full tables, including ranges and per-seed values, are in [`RESULTS.md`](RESULTS.md).

## Repository layout

```
figures/                Manuscript figures 1–11
experiments/
  models.py             LSTM, GRU, TCN and Transformer definitions
  run_experiments.py    Copy Memory and Adding Problem runner
  run_all.ps1           Full Copy Memory + Adding Problem protocol
  run_adding.ps1        Adding Problem protocol
  make_figures.py       Figure generation
  results/              Per-seed JSON and summary JSON
  logs/                 Console logs for every run
data/
  summary.csv           One row per configuration
  per_seed.csv          One row per seed
  all_results.json      Summaries and raw records
search/
  search_protocol.md    Databases, Boolean strings and screening rules
RESULTS.md              Generated result tables and interpretation
CITATION.cff            Citation metadata
```

Run `python experiments/make_figures.py` from the repository root to regenerate all 11 figures at 600 dpi. Figures 7 and 8 read `data/summary.csv`. Figure 11 uses the published point estimates in Table 8. Run `python build_repo_assets.py` after new diagnostics to refresh the summary tables before plotting.

## Reproducing the diagnostics

```powershell
cd experiments
pip install -r requirements.txt
.\run_all.ps1
python ../build_repo_assets.py
python make_figures.py
```

A single configuration can be run directly:

```powershell
python run_experiments.py --task copy --model lstm --hidden 128 --seeds 5 `
  --epochs 40 --train-size 4000 --test-size 2000 --out results
```

All runs used PyTorch 2.8.0+cpu, Python 3.12.9 and four CPU threads. Copy Memory took about
72 minutes for the five configurations; the Adding Problem runs are dominated by the T = 750
cases. The hardware, seeds and epoch counts are recorded in every summary JSON.

## Scope and limitations

The diagnostics are deliberately small and CPU-only. They demonstrate mechanism and metric
behaviour; they are not a large-scale architecture benchmark, and no significance test across
architectures is claimed. The review component is structured and PRISMA-informed, not a registered
systematic review. Database export counts were not retained during searching, and that omission is
reported in the manuscript rather than reconstructed.



## Licence

The code is released under the MIT licence ([`LICENSE`](LICENSE)). The manuscript text and figures
are released under CC BY 4.0.



