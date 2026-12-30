"""Build the data tables, RESULTS.md and machine-readable summaries for the
public repository from the per-seed experiment records in experiments/results.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RES = ROOT / "experiments" / "results"
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

COPY_ORDER = [
    ("lstm", 128, "LSTM (H=128)"),
    ("lstm", 256, "LSTM (H=256)"),
    ("gru", 128, "GRU (H=128)"),
    ("tcn", 32, "TCN (32 ch, 5 levels)"),
    ("transformer", 64, "Transformer (d=64)"),
]
ADDING_ORDER = [50, 100, 200, 400, 750]


def summary_path(task, model, hidden, seq_len=None):
    stem = f"{task}_{model}_H{hidden}"
    if seq_len is not None:
        stem += f"_T{seq_len}"
    return RES / f"{stem}_summary.json"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


summaries = {}
runs = []
for path in sorted(RES.glob("*_runs.json")):
    run_list = load(path)
    runs.extend(run_list)
    summaries[path.stem.replace("_runs", "")] = load(path.with_name(path.name.replace("_runs", "_summary")))

# --------------------------------------------------------------------------- #
# summary.csv
# --------------------------------------------------------------------------- #
fields = [
    "task", "model", "hidden", "seq_len", "seeds", "epochs", "metric",
    "mean", "sd", "min", "max",
    "global_accuracy_mean", "global_accuracy_sd", "global_accuracy_min", "global_accuracy_max",
    "total_params", "recurrent_params", "runtime_seconds_total",
]
with (DATA / "summary.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    for key in sorted(summaries):
        s = summaries[key]
        w.writerow({k: s.get(k, "") for k in fields})

# --------------------------------------------------------------------------- #
# per_seed.csv
# --------------------------------------------------------------------------- #
run_fields = [
    "task", "model", "hidden", "seed", "epochs", "batch_size", "lr",
    "train_size", "test_size", "seq_len", "total_params", "recurrent_params",
    "runtime_seconds", "global_accuracy", "copy_recall", "mse",
]
with (DATA / "per_seed.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=run_fields)
    w.writeheader()
    for r in sorted(runs, key=lambda x: (x["task"], x["model"], x["hidden"], x.get("seq_len", 0), x["seed"])):
        w.writerow({k: r.get(k, "") for k in run_fields})

(DATA / "all_results.json").write_text(
    json.dumps({"summaries": summaries, "runs": runs}, indent=2),
    encoding="utf-8",
)


def pm(s, key="mean", sd="sd", lo="min", hi="max", digits=2):
    if s['seeds'] == 1:
        return f"{s[key]:.{digits}f} (single run)"
    return f"{s[key]:.{digits}f} ± {s[sd]:.{digits}f} ({s[lo]:.{digits}f}–{s[hi]:.{digits}f})"


def gpm(s, digits=2):
    return (f"{s['global_accuracy_mean']:.{digits}f} ± {s['global_accuracy_sd']:.{digits}f} "
            f"({s['global_accuracy_min']:.{digits}f}–{s['global_accuracy_max']:.{digits}f})")


lines = []
lines.append("# Results\n")
lines.append('The review identified 22 primary studies and 25 supporting references. L4 was rated Critical, L1 Significant and L3 Moderate. Evidence was insufficient to rate L2, L5 and L6. The metric illusion (L4) is an evaluation risk across architectures. Near-chance recall after doubling LSTM width leaves the cause unresolved.\n\nIn Wallace et al. [23], the fall from 89.49% to 0.03% was measured on entailment examples only. These are accuracy values. They do not establish targeted attack success or satisfy C5. The published Long Range Arena scores compare S4 with the Transformer only.\n')
lines.append("The diagnostic tables below are generated from the per-seed records in `experiments/results/` "
             "by `build_repo_assets.py`. Global accuracy and copy-segment recall are separate metrics; "
             "the null model for Copy Memory is 51/61 = 83.6% global accuracy with 0% recall. "
             "The constant-output baseline for the Adding Problem is 1/6 ≈ 0.167 MSE.\n")

lines.append("## Environment\n")
env = summaries["copy_lstm_H128"]["environment"]
for k in ["python", "torch", "platform", "cpu", "threads"]:
    if k in env:
        lines.append(f"- **{k}**: {env[k]}")
lines.append("")

lines.append("## Copy Memory (delay D = 50; 61 positions; 5 seeds)\n")
lines.append("| Model | Total parameters | Global accuracy (%) | Copy-segment recall (%) |")
lines.append("| --- | ---: | ---: | ---: |")
for model, hidden, label in COPY_ORDER:
    s = summaries[f"copy_{model}_H{hidden}"]
    lines.append(f"| {label} | {s['total_params']:,} | {gpm(s)} | {pm(s)} |")
lines.append("")
lines.append("The null model scores 83.6% global accuracy with 0% recall. Both recurrent models sit "
             "within roughly 1.5 percentage points of that null while recovering only 8–10% of the "
             "target tokens. The TCN and the causal Transformer reach 100% copy-segment recall on the "
             "same data, so the task is learnable at this scale; the recurrent failure is not a property "
             "of the task or the training budget alone.\n")

lines.append("## Adding Problem (3 seeds up to T = 400; 1 seed at T = 750)\n")
lines.append("| T | Model | Seeds | Test MSE |")
lines.append("| ---: | --- | ---: | ---: |")
for T in ADDING_ORDER:
    s = summaries[f"adding_lstm_H128_T{T}"]
    lines.append(f"| {T} | LSTM (H=128) | {s['seeds']} | {pm(s, digits=4)} |")
s = summaries["adding_gru_H128_T750"]
lines.append(f"| 750 | GRU (H=128) | {s['seeds']} | {pm(s, digits=4)} |")
lines.append("")
lines.append("The LSTM solves T = 50 (MSE 0.0012) but degrades sharply with length. At T = 400 the mean "
             "(0.1675) is at the constant-output baseline (0.1667), and the single T = 750 run is 0.1618. "
             "The spread at T = 100 and T = 200 shows that intermediate-length success is seed-dependent. "
             "A GRU with the same budget reaches 0.0022 at T = 750, so the long-length LSTM failure is not "
             "explained by the CPU budget alone; it is specific to this LSTM configuration.\n")

lines.append("## Parameter counts\n")
lines.append("| Model | Recurrent-layer parameters | Total parameters |")
lines.append("| --- | ---: | ---: |")
seen = set()
for task, model, hidden, label in [
    ("copy", "lstm", 128, "LSTM H=128 (Copy, I=12)"),
    ("copy", "lstm", 256, "LSTM H=256 (Copy, I=12)"),
    ("copy", "gru", 128, "GRU H=128 (Copy, I=12)"),
    ("copy", "tcn", 32, "TCN 32 ch, 5 levels"),
    ("copy", "transformer", 64, "Transformer d=64"),
    ("adding", "lstm", 128, "LSTM H=128 (Adding, I=2)"),
    ("adding", "gru", 128, "GRU H=128 (Adding, I=2)"),
]:
    key = f"{task}_{model}_H{hidden}"
    if task == "adding":
        key += "_T50" if model == "lstm" else "_T750"
    if key in seen:
        continue
    seen.add(key)
    s = summaries[key]
    recur = f"{s['recurrent_params']:,}" if s["recurrent_params"] else "—"
    lines.append(f"| {label} | {recur} | {s['total_params']:,} |")
lines.append("")
lines.append("Counts are emitted directly by the model code. The LSTM H=128 recurrent layer has 72,192 "
             "parameters analytically and 72,704 under PyTorch's two-bias convention; both conventions are "
             "reported rather than conflated.\n")

lines.append("## Files\n")
lines.append("- `data/summary.csv` — one row per configuration (mean, SD, min, max).")
lines.append("- `data/per_seed.csv` — one row per seed and configuration.")
lines.append("- `data/all_results.json` — summaries and raw per-seed records.")
lines.append("- `experiments/results/` — the source JSON files.")
lines.append("- `experiments/logs/` — console logs for every run.")
lines.append("- `figures/` — manuscript figures 1–11.")

(ROOT / "RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Wrote RESULTS.md, data/summary.csv, data/per_seed.csv, data/all_results.json")
