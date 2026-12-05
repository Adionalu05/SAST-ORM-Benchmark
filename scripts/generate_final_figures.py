
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

OUT = Path("figures")
OUT.mkdir(exist_ok=True)

TOOLS = ["semgrep", "opengrep", "sonarqube", "joern"]

NAMES = {
    "semgrep": "Semgrep",
    "opengrep": "Opengrep",
    "sonarqube": "SonarQube",
    "joern": "Joern"
}

MODES = ["default", "tuned"]

plt.rcParams.update({
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 10,
    "pdf.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False
})

generated = []


def load(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()

    for col in ["tool", "tool_a", "tool_b"]:
        if col in df.columns:
            df[col] = df[col].str.lower()

    if "mode" in df.columns:
        df["mode"] = (
            df["mode"].str.lower()
            .replace("baseline", "default")
        )

    return df


def save(fig, name):
    if not fig.get_constrained_layout():
        fig.tight_layout()

    for ext in ["png", "pdf"]:
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=300, bbox_inches="tight")
        generated.append(path)

    plt.close(fig)
    print(f"CREATED: {name}")


def percentage_axis(ax):
    ax.set_ylim(0, 105)
    ax.set_ylabel("Score (%)")
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)


performance = load(
    "tables/rq1_performance_comparison.csv"
)

assert len(performance) == 8

# FIGURE 1: Overall performance

df = (
    performance[performance["mode"] == "default"]
    .set_index("tool")
    .reindex(TOOLS)
)

fig, ax = plt.subplots(figsize=(8, 4.5))

x = np.arange(len(TOOLS))
width = 0.25

for i, metric in enumerate(
    ["precision", "recall", "f1-score"]
):
    bars = ax.bar(
        x + (i - 1) * width,
        df[metric],
        width,
        label=metric.title()
    )

    ax.bar_label(bars, fmt="%.1f", fontsize=8)

ax.set_xticks(x, [NAMES[t] for t in TOOLS])
ax.set_title("Overall SAST Performance: Default/Baseline")
percentage_axis(ax)
ax.legend(loc="upper center", ncol=3)

save(fig, "fig01_overall_performance")


# FIGURE 2: Default vs tuned

fig, ax = plt.subplots(figsize=(8, 4.5))

for i, mode in enumerate(MODES):
    df = (
        performance[performance["mode"] == mode]
        .set_index("tool")
        .reindex(TOOLS)
    )

    bars = ax.bar(
        x + (i - 0.5) * 0.35,
        df["f1-score"],
        0.35,
        label=(
            "Default/Baseline"
            if mode == "default"
            else "Tuned"
        )
    )

    ax.bar_label(bars, fmt="%.1f", fontsize=8)

ax.set_xticks(x, [NAMES[t] for t in TOOLS])
ax.set_title("Default vs Tuned F1-score")
percentage_axis(ax)
ax.legend()

save(fig, "fig02_default_vs_tuned")


# FIGURES 3 AND 4: Group performance

for group, number in [
    ("language", "03"),
    ("framework", "04")
]:

    df = load(
        f"tables/rq1_performance_by_{group}.csv"
    )

    groups = sorted(df[group].unique())

    fig, axes = plt.subplots(
        2, 1,
        figsize=(10, 8),
        sharey=True
    )

    xg = np.arange(len(groups))

    for ax, mode in zip(axes, MODES):

        subset = df[df["mode"] == mode]

        for i, tool in enumerate(TOOLS):

            values = (
                subset[subset["tool"] == tool]
                .set_index(group)
                .reindex(groups)["f1-score"]
            )

            ax.bar(
                xg + (i - 1.5) * 0.2,
                values,
                0.2,
                label=NAMES[tool]
            )

        ax.set_xticks(xg, groups)
        ax.set_title(
            "Default/Baseline"
            if mode == "default"
            else "Tuned"
        )

        percentage_axis(ax)
        ax.legend(ncol=4, fontsize=8)

    fig.suptitle(f"F1-score by {group.title()}")

    save(fig, f"fig{number}_performance_by_{group}")


# FIGURE 5: Cohen's kappa agreement

agreement = load(
    "tables/rq2_pairwise_agreement.csv"
)

fig, axes = plt.subplots(1, 2, figsize=(12, 5), layout='constrained')

for ax, mode in zip(axes, MODES):

    matrix = np.eye(len(TOOLS))

    for _, row in agreement[
        agreement["mode"] == mode
    ].iterrows():

        i = TOOLS.index(row["tool_a"])
        j = TOOLS.index(row["tool_b"])

        matrix[i, j] = row["cohen_kappa"]
        matrix[j, i] = row["cohen_kappa"]

    im = ax.imshow(
        matrix,
        vmin=-1,
        vmax=1,
        cmap="RdBu"
    )

    for i in range(4):
        for j in range(4):
            ax.text(
                j, i,
                f"{matrix[i, j]:.2f}",
                ha="center",
                va="center",
                color=(
                    "white"
                    if abs(matrix[i, j]) > 0.65
                    else "black"
                )
            )

    ax.set_xticks(
        range(4),
        [NAMES[t] for t in TOOLS],
        rotation=35,
        ha="right"
    )

    ax.set_yticks(
        range(4),
        [NAMES[t] for t in TOOLS]
    )

    ax.set_title(
        "Default/Baseline"
        if mode == "default"
        else "Tuned"
    )

fig.colorbar(im, ax=axes, shrink=0.75, label="Cohen's kappa")
fig.suptitle("Pairwise Tool Agreement")

save(fig, "fig05_tool_agreement")


# FIGURE 6: Tool combinations

comb = load(
    "tables/rq2_tool_combinations.csv"
)

fig, axes = plt.subplots(2, 1, figsize=(9, 8))

for ax, mode in zip(axes, MODES):

    df = comb[
        comb["mode"] == mode
    ].sort_values("f1-score").copy()

    labels = [
        f"{NAMES[a]} + {NAMES[b]} ({s})"
        for a, b, s in zip(
            df["tool_a"],
            df["tool_b"],
            df["strategy"]
        )
    ]

    bars = ax.barh(labels, df["f1-score"])
    ax.bar_label(bars, fmt="%.1f", fontsize=8)

    ax.set_xlim(0, 105)
    ax.set_xlabel("F1-score (%)")

    ax.set_title(
        "Default/Baseline"
        if mode == "default"
        else "Tuned"
    )

save(fig, "fig06_tool_combinations")


# FIGURE 7: Root causes

root = load(
    "tables/rq3_root_cause_catalogue.csv"
).sort_values("count")

fig, ax = plt.subplots(figsize=(9, 6))

bars = ax.barh(
    root["root_cause"].str.replace("_", " "),
    root["count"]
)

ax.bar_label(bars, fontsize=9)
ax.set_xlabel("Reviewed error observations")
ax.set_title("Root Cause Distribution (n=43)")
ax.set_xlim(0, root["count"].max() + 2)

save(fig, "fig07_root_causes")


# FIGURE 8: Runtime and standard deviation

runtime = load(
    "results/statistics/runtime_statistics.csv"
)

fig, ax = plt.subplots(figsize=(8, 5))

for i, mode in enumerate(MODES):

    df = (
        runtime[runtime["mode"] == mode]
        .set_index("tool")
        .reindex(TOOLS)
    )

    ax.bar(
        x + (i - 0.5) * 0.35,
        df["mean_s"],
        0.35,
        yerr=df["stddev_s"],
        capsize=4,
        label=(
            "Default/Baseline"
            if mode == "default"
            else "Tuned"
        )
    )

ax.set_xticks(x, [NAMES[t] for t in TOOLS])
ax.set_ylabel("Runtime (seconds)")
ax.set_title("Mean Runtime and Standard Deviation (n=3)")
ax.legend()

save(fig, "fig08_runtime")


# FIGURE 9: Bootstrap confidence intervals

ci = load(
    "results/statistics/confidence_intervals.csv"
)

ci["metric"] = ci["metric"].str.lower()

fig, axes = plt.subplots(
    2, 2,
    figsize=(12, 8)
)

for ax, metric in zip(
    axes.flat,
    ["precision", "recall", "f1-score", "accuracy"]
):

    df = ci[ci["metric"] == metric].copy()

    assert len(df) == 8

    df["label"] = [
        f"{NAMES[t]} ({m})"
        for t, m in zip(df["tool"], df["mode"])
    ]

    y = np.arange(len(df))

    errors = np.array([
        df["estimate"] - df["ci_lower"],
        df["ci_upper"] - df["estimate"]
    ])

    ax.errorbar(
        df["estimate"],
        y,
        xerr=errors,
        fmt="o",
        capsize=4
    )

    ax.set_yticks(y, df["label"])
    ax.set_xlim(0, 100)
    ax.set_xlabel("Score (%)")
    ax.set_title(metric.title())
    ax.grid(axis="x", alpha=0.2)

fig.suptitle("95% Bootstrap Confidence Intervals")

save(fig, "fig09_confidence_intervals")


# FINAL VALIDATION

assert len(generated) == 18

for path in generated:
    assert path.exists()
    assert path.stat().st_size > 0

print("\n=== FINAL FIGURES VALIDATION ===")
print("Figures:", len(generated) // 2)
print("PNG files:", len(generated) // 2)
print("PDF files:", len(generated) // 2)
print("Total generated files:", len(generated))
print("FIGURE GENERATION: PASSED")
