import csv
import numpy as np
from pathlib import Path
from collections import defaultdict

root = Path(__file__).resolve().parents[1]

base = root / "results/processed"
output = root / "results/statistics"

SEED = 42
N_BOOTSTRAP = 10000

rng = np.random.default_rng(SEED)

tools = ["semgrep", "opengrep", "sonarqube", "joern"]

with (root / "ground_truth/labels.csv").open() as f:
    labels = list(csv.DictReader(f))

assert len(labels) == 180

truth = {
    r["case_id"]: r["expected_label"]
    for r in labels
}

groups = defaultdict(list)

for row in labels:
    groups[row["framework"]].append(row)

assert len(groups) == 6

pairs = []

for framework, rows in sorted(groups.items()):

    rows = sorted(rows, key=lambda r: r["case_id"])

    assert len(rows) == 30

    framework_pairs = []

    for i in range(0, len(rows), 2):

        a, b = rows[i:i+2]

        assert a["pattern"] == b["pattern"]

        assert {
            a["expected_label"],
            b["expected_label"]
        } == {"safe", "unsafe"}

        framework_pairs.append([
            a["case_id"],
            b["case_id"]
        ])

    pairs.append(framework_pairs)

cases = sorted(truth)
case_index = {c: i for i, c in enumerate(cases)}

y_true = np.array([
    truth[c] == "unsafe" for c in cases
])

pair_indices = np.array([
    [
        [case_index[c] for c in pair]
        for pair in group
    ]
    for group in pairs
])

assert pair_indices.shape == (6, 15, 2)

samples = []

for group in pair_indices:

    selected = rng.integers(
        0, 15,
        size=(N_BOOTSTRAP, 15)
    )

    samples.append(
        group[selected].reshape(N_BOOTSTRAP, 30)
    )

indices = np.concatenate(samples, axis=1)

assert indices.shape == (N_BOOTSTRAP, 180)


def divide(a, b):

    return np.divide(
        a, b,
        out=np.zeros_like(a, dtype=float),
        where=b != 0
    )


def metrics(y, p):

    tp = np.sum(y & p, axis=-1)
    tn = np.sum(~y & ~p, axis=-1)
    fp = np.sum(~y & p, axis=-1)
    fn = np.sum(y & ~p, axis=-1)

    return {
        "Precision": divide(tp, tp + fp),
        "Recall": divide(tp, tp + fn),
        "F1-score": divide(
            2 * tp, 2 * tp + fp + fn
        ),
        "Accuracy": divide(
            tp + tn, tp + tn + fp + fn
        )
    }


results = []

print("=== BOOTSTRAP CONFIDENCE INTERVALS ===")
print("Confidence level: 95%")
print("Bootstrap repetitions:", N_BOOTSTRAP)
print("Random seed:", SEED)
print("Frameworks:", len(groups))
print("Safe/unsafe pairs:", 90)

for tool in tools:

    for mode in ["default", "tuned"]:

        actual_mode = (
            "baseline"
            if tool == "joern" and mode == "default"
            else mode
        )

        path = base / tool / f"{actual_mode}_evaluation.csv"

        with path.open() as f:
            rows = list(csv.DictReader(f))

        assert len(rows) == 180

        predictions = {}

        for row in rows:

            case = row["case_id"]

            expected = row.get(
                "expected_label",
                row.get("ground_truth")
            )

            predicted = row.get(
                "predicted_label",
                row.get("prediction")
            )

            assert case not in predictions
            assert expected == truth[case]
            assert predicted in {"safe", "unsafe"}

            predictions[case] = predicted == "unsafe"

        assert predictions.keys() == truth.keys()

        y_pred = np.array([
            predictions[c] for c in cases
        ])

        point = metrics(y_true, y_pred)

        bootstrap = metrics(
            y_true[indices],
            y_pred[indices]
        )

        print(f"\n{tool} - {actual_mode}")

        for metric, values in bootstrap.items():

            lower, upper = np.percentile(
                values, [2.5, 97.5]
            )

            estimate = float(point[metric])

            results.append({
                "Tool": tool,
                "Mode": actual_mode,
                "Metric": metric,
                "Estimate": round(estimate * 100, 4),
                "CI_Lower": round(lower * 100, 4),
                "CI_Upper": round(upper * 100, 4),
                "Bootstrap_Repetitions": N_BOOTSTRAP,
                "Seed": SEED
            })

            print(
                f"{metric}: {estimate:.2%} "
                f"[{lower:.2%}, {upper:.2%}]"
            )

assert len(results) == 32

path = output / "confidence_intervals.csv"

with path.open("w", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(results[0].keys())
    )

    writer.writeheader()
    writer.writerows(results)

print("\nTotal confidence intervals:", len(results))
print("Pair validation: PASSED")
print("Ground truth validation: PASSED")
print("BOOTSTRAP ANALYSIS: PASSED")
print("Results saved:", path)
