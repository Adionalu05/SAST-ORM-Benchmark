import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


parser = argparse.ArgumentParser()
parser.add_argument("--dataset", default="pilot")
args = parser.parse_args()

base = Path(args.dataset)

input_file = (
    base / "results/comparison/performance_comparison.csv"
)

output_dir = base / "figures"
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)

df.columns = df.columns.str.strip().str.lower()

df["mode"] = df["mode"].replace({
    "baseline": "default"
})

tools = ["Semgrep", "Opengrep", "SonarQube", "Joern"]

metrics = {
    "precision": "Precision",
    "recall": "Recall",
    "f1-score": "F1-score",
    "accuracy": "Accuracy"
}

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "figure.dpi": 150
})


def save_figure(fig, name):
    fig.tight_layout()

    fig.savefig(
        output_dir / f"{name}.png",
        dpi=300,
        bbox_inches="tight"
    )

    fig.savefig(
        output_dir / f"{name}.pdf",
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Generated: {name}.png and {name}.pdf")


for metric, title in metrics.items():

    default = (
        df[df["mode"] == "default"]
        .set_index("tool")
        .reindex(tools)[metric]
    )

    tuned = (
        df[df["mode"] == "tuned"]
        .set_index("tool")
        .reindex(tools)[metric]
    )

    x = np.arange(len(tools))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))

    bars1 = ax.bar(
        x - width / 2,
        default,
        width,
        label="Default / Baseline"
    )

    bars2 = ax.bar(
        x + width / 2,
        tuned,
        width,
        label="Tuned"
    )

    ax.bar_label(bars1, fmt="%.2f", padding=3)
    ax.bar_label(bars2, fmt="%.2f", padding=3)

    ax.set_title(f"SAST Tools - {title} Comparison")
    ax.set_ylabel(f"{title} (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(tools)
    ax.set_ylim(0, 120)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2, frameon=False)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)

    save_figure(
        fig,
        metric.replace("-", "_") + "_comparison"
    )


errors = (
    df.groupby("mode")[["fp", "fn"]]
    .sum()
    .reindex(["default", "tuned"])
)

fig, ax = plt.subplots(figsize=(8, 5))

x = np.arange(2)
width = 0.35

bars1 = ax.bar(
    x - width / 2,
    errors["fp"],
    width,
    label="False Positives"
)

bars2 = ax.bar(
    x + width / 2,
    errors["fn"],
    width,
    label="False Negatives"
)

ax.bar_label(bars1, padding=3)
ax.bar_label(bars2, padding=3)

ax.set_title("Classification Errors")
ax.set_ylabel("Number of Errors")
ax.set_xticks(x)
ax.set_xticklabels(["Default / Baseline", "Tuned"])
ax.set_ylim(0, max(1, errors.max().max()) + 2)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2, frameon=False)
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

save_figure(fig, "classification_errors")

print("\nAll charts generated successfully.")
print(f"Output directory: {output_dir}")
