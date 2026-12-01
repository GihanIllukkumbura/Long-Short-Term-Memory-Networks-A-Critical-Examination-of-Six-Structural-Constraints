"""Generate the result figures for the manuscript.

Figures 3, 5, 6, 7 and 8 use the author-run results. Figures 9 and 10 are
conceptual diagrams with no encoded measured values; Figure 11 plots the published
pMNIST and LRA point estimates used in the manuscript's benchmark table.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
FIG = ROOT.parent / "figures_revised"
FIG.mkdir(parents=True, exist_ok=True)
NULL_ACC = 100.0 * 51 / 61


def load(key):
    p = RES / f"{key}_summary.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def load_runs(key):
    p = RES / f"{key}_runs.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def fig3():
    stages = [
        "Records identified in IEEE Xplore, ACM Digital Library,\narXiv, MDPI and PubMed",
        "Duplicate removal by title, DOI/arXiv identifier\nand first-author/year",
        "Title and abstract screening",
        "Full-text eligibility review",
        "Backward chaining to foundational papers",
        "Final corpus: 47 references\n(38 peer-reviewed or archival; 9 preprints)",
    ]
    fig, ax = plt.subplots(figsize=(6.2, 5.4), dpi=200)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    top, bottom = 0.90, 0.12
    heights = (top - bottom) / len(stages)
    for i, text in enumerate(stages):
        y = top - (i + 1) * heights + 0.02
        face = "#F4D6A0" if i == len(stages) - 1 else "#DCE6F1"
        _box(ax, 0.08, y, 0.84, heights - 0.045, text, face=face, size=8.5)
        if i < len(stages) - 1:
            _arrow(ax, 0.5, y, 0.5, y - 0.028)
    ax.text(0.5, 0.985, "PRISMA-informed screening workflow", ha="center", va="top", fontsize=10.5)
    ax.text(0.5, 0.02, "Intermediate counts were not retained and are therefore not shown.",
            ha="center", va="bottom", fontsize=8, style="italic")
    fig.tight_layout()
    fig.savefig(FIG / "fig3_new.png", bbox_inches="tight")
    plt.close(fig)


def fig5():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.5), dpi=200)
    for ax in axes:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 3)
        ax.axis("off")

    axes[0].set_title("Recurrent processing", fontsize=10)
    xs = [1.2, 3.2, 5.2, 7.2]
    labels = ["$h_1$", "$h_2$", "$h_3$", r"$\cdots$"]
    for x, lab in zip(xs, labels):
        axes[0].add_patch(FancyBboxPatch((x - 0.55, 1.25), 1.1, 0.7,
                                         boxstyle="round,pad=0.04", facecolor="#DCE6F1",
                                         edgecolor="black", linewidth=0.8))
        axes[0].text(x, 1.6, lab, ha="center", va="center", fontsize=11)
    for a, b in zip(xs[:-1], xs[1:]):
        axes[0].annotate("", xy=(b - 0.6, 1.6), xytext=(a + 0.6, 1.6),
                         arrowprops=dict(arrowstyle="-|>", color="#333333", lw=1))
    axes[0].text(8.8, 1.6, "$h_T$", ha="center", va="center", fontsize=11)
    axes[0].text(5, 0.45, "Each step requires the completed previous state;\n"
                          "the chain cannot be evaluated in parallel.",
                 ha="center", va="center", fontsize=8.5)

    axes[1].set_title("Parallel sequence processing", fontsize=10)
    xs2 = [2.0, 4.0, 6.0, 8.0]
    for x in xs2:
        axes[1].add_patch(FancyBboxPatch((x - 0.35, 0.55), 0.7, 0.55,
                                         boxstyle="round,pad=0.03", facecolor="#DCE6F1",
                                         edgecolor="black", linewidth=0.8))
        axes[1].add_patch(FancyBboxPatch((x - 0.35, 2.0), 0.7, 0.55,
                                         boxstyle="round,pad=0.03", facecolor="#DD8452",
                                         edgecolor="black", linewidth=0.8))
    for x1 in xs2:
        for x2 in xs2:
            axes[1].plot([x1, x2], [2.0, 1.1], color="#4C72B0", lw=0.5, alpha=0.55)
    axes[1].text(5, 0.2, "Positions are combined without a temporal chain\n"
                         "during training; attention cost still grows with length.",
                 ha="center", va="center", fontsize=8.5)

    fig.text(0.5, 0.015, "Conceptual diagram only — no timing values are encoded.",
             ha="center", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(FIG / "fig5_new.png", bbox_inches="tight")
    plt.close(fig)


def fig6():
    fig, ax = plt.subplots(figsize=(6.4, 3.9), dpi=200)
    t = np.logspace(np.log10(50), np.log10(10000), 200)
    for h, colour in [(128, "#4C72B0"), (256, "#DD8452"), (512, "#55A868")]:
        ax.plot(t, t / h, label=f"H = {h}", color=colour, linewidth=1.4)
    ax.axhline(1.0, color="black", linestyle="--", linewidth=1)
    ax.text(55, 1.15, "T = H", fontsize=8)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Sequence length T")
    ax.set_ylabel("Dimensional ratio T / H")
    ax.set_xlim(50, 10000)
    ax.set_ylim(0.1, 200)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.text(0.02, 0.01, "Dimensional ratio only — not a measure of retained information.",
             fontsize=7.5, style="italic")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(FIG / "fig6_new.png", bbox_inches="tight")
    plt.close(fig)


def fig7():
    keys = [("LSTM H=128", "copy_lstm_H128"), ("LSTM H=256", "copy_lstm_H256"),
            ("GRU H=128", "copy_gru_H128"), ("TCN", "copy_tcn_H32"),
            ("Transformer", "copy_transformer_H64")]
    labels, acc, acc_sd, rec, rec_sd = [], [], [], [], []
    for label, key in keys:
        s = load(key)
        if not s:
            continue
        labels.append(label)
        acc.append(s["global_accuracy_mean"])
        acc_sd.append(s["global_accuracy_sd"])
        rec.append(s["mean"])
        rec_sd.append(s["sd"])
    x = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
    ax.bar(x - 0.19, acc, 0.38, yerr=acc_sd, capsize=3, label="Global accuracy",
           color="#4C72B0", edgecolor="black", linewidth=0.5)
    ax.bar(x + 0.19, rec, 0.38, yerr=rec_sd, capsize=3, label="Copy-segment recall",
           color="#DD8452", edgecolor="black", linewidth=0.5)
    ax.axhline(NULL_ACC, color="black", linestyle="--", linewidth=1,
               label=f"Null baseline ({NULL_ACC:.1f}%)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=15, ha="right")
    ax.set_ylabel("Percent")
    ax.set_ylim(0, 105)
    ax.legend(frameon=False, fontsize=8, ncol=3, loc="lower center",
              bbox_to_anchor=(0.5, 1.0))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig7_new.png", bbox_inches="tight")
    plt.close(fig)


def fig8():
    series = [("LSTM H=128", "copy_lstm_H128", "#4C72B0", "o"),
              ("LSTM H=256", "copy_lstm_H256", "#1F3B57", "s"),
              ("GRU H=128", "copy_gru_H128", "#55A868", "^"),
              ("TCN", "copy_tcn_H32", "#C44E52", "D"),
              ("Transformer", "copy_transformer_H64", "#8172B2", "v")]
    fig, ax = plt.subplots(figsize=(6.6, 4.2), dpi=200)
    for label, key, colour, marker in series:
        runs = load_runs(key)
        if not runs:
            continue
        xs = [r["global_accuracy"] for r in runs]
        ys = [r["copy_recall"] for r in runs]
        ax.scatter(xs, ys, s=46, color=colour, marker=marker, edgecolor="black",
                   linewidth=0.5, label=f"{label} (n={len(runs)})", zorder=3)
    ax.axvline(NULL_ACC, color="black", linestyle="--", linewidth=1)
    ax.text(NULL_ACC + 0.25, 55, f"Null baseline\n({NULL_ACC:.1f}%)", fontsize=8)
    ax.set_xlabel("Global sequence accuracy (%)")
    ax.set_ylabel("Copy-segment recall (%)")
    ax.set_xlim(82, 102)
    ax.set_ylim(-5, 108)
    ax.legend(frameon=False, fontsize=7.5, loc="center right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig8_new.png", bbox_inches="tight")
    plt.close(fig)


def _box(ax, x, y, w, h, text, face="#DCE6F1", size=9):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
                         linewidth=0.8, edgecolor="black", facecolor=face)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, wrap=True)


def _arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=11, linewidth=0.9, color="#333333"))


def fig9():
    fig, ax = plt.subplots(figsize=(7.2, 4.1), dpi=200)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    _box(ax, 0.29, 0.38, 0.42, 0.22,
         "LSTM training outcome\nseed-to-seed variance and instability", face="#F4D6A0", size=9.5)
    items = [
        (0.02, 0.72, 0.22, 0.15, "Learning rate\nand schedule"),
        (0.39, 0.74, 0.22, 0.15, "Hidden size\nand depth"),
        (0.76, 0.72, 0.22, 0.15, "Initialisation"),
        (0.02, 0.12, 0.22, 0.15, "Input and\nrecurrent dropout"),
        (0.39, 0.08, 0.22, 0.15, "Gradient-clipping\nthreshold"),
        (0.76, 0.12, 0.22, 0.15, "Batch size and\nBPTT truncation"),
    ]
    for x, y, w, h, text in items:
        _box(ax, x, y, w, h, text)
        cx, cy = x + w / 2, y + h / 2
        _arrow(ax, cx, y + h if y < 0.5 else y, 0.5, 0.38 if y < 0.5 else 0.60)
    ax.text(0.5, 0.97, "Interacting hyperparameters in LSTM training", ha="center",
            va="top", fontsize=11)
    ax.text(0.5, 0.01, "Conceptual diagram only — no measured values are encoded.",
            ha="center", va="bottom", fontsize=8, style="italic")
    fig.tight_layout()
    fig.savefig(FIG / "fig9_new.png", bbox_inches="tight")
    plt.close(fig)


def fig10():
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    _box(ax, 0.02, 0.62, 0.26, 0.14, "Temporal coupling")
    _box(ax, 0.02, 0.42, 0.26, 0.14, "Gate interaction")
    _box(ax, 0.02, 0.22, 0.26, 0.14, "Saturating compression")
    for y in (0.69, 0.49, 0.29):
        _arrow(ax, 0.28, y, 0.40, 0.49)
    _box(ax, 0.40, 0.38, 0.22, 0.22, "Compressed\nhidden state\nh(t)", face="#F4D6A0")
    _arrow(ax, 0.62, 0.49, 0.74, 0.49)
    _box(ax, 0.74, 0.38, 0.24, 0.22, "Attribution and\nrobustness deficit", face="#E6B8B7")
    _box(ax, 0.40, 0.76, 0.22, 0.13, "Adversarial\nperturbation", face="#E6B8B7")
    _arrow(ax, 0.51, 0.76, 0.51, 0.60)
    ax.text(0.5, 0.97, "Compound sources of LSTM opacity and adversarial exposure",
            ha="center", va="top", fontsize=11)
    ax.text(0.5, 0.01, "Conceptual mechanism diagram only — no measured values are encoded.",
            ha="center", va="bottom", fontsize=8, style="italic")
    fig.tight_layout()
    fig.savefig(FIG / "fig10_new.png", bbox_inches="tight")
    plt.close(fig)


def fig11():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.4), dpi=200)
    pmodels = ["LSTM", "GRU", "TCN", "Transformer", "S4"]
    pvals = [85.7, 87.3, 97.2, 97.9, 98.70]
    axes[0].bar(pmodels, pvals, color=["#4C72B0"] * 3 + ["#55A868", "#C44E52"],
                edgecolor="black", linewidth=0.5)
    axes[0].set_ylim(70, 102)
    axes[0].set_ylabel("pMNIST accuracy (%)")
    axes[0].set_title("Permuted MNIST", fontsize=10)
    axes[0].tick_params(axis="x", rotation=20)
    lmodels = ["Transformer", "S4"]
    lvals = [53.66, 86.09]
    axes[1].bar(lmodels, lvals, color=["#55A868", "#C44E52"],
                edgecolor="black", linewidth=0.5)
    axes[1].set_ylim(0, 100)
    axes[1].set_ylabel("LRA average")
    axes[1].set_title("Long Range Arena", fontsize=10)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig11_new.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    fig3()
    fig5()
    fig6()
    fig7()
    fig8()
    fig9()
    fig10()
    fig11()
    print("figures written to", FIG)
