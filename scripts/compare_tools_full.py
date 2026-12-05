import csv
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]

processed = root / "results/processed"
tables = root / "tables"

tables.mkdir(parents=True, exist_ok=True)

with (root / "ground_truth/labels.csv").open() as f:
    labels = list(csv.DictReader(f))

assert len(labels) == 180

truth = {r["case_id"]: r for r in labels}

assert len(truth) == 180

tools = {
    "Semgrep": ("semgrep", ["default", "tuned"]),
    "Opengrep": ("opengrep", ["default", "tuned"]),
    "SonarQube": ("sonarqube", ["default", "tuned"]),
    "Joern": ("joern", ["baseline", "tuned"])
}

summary = []
combined = []

for tool, (folder, modes) in tools.items():

    for mode in modes:

        path = processed / folder / f"{mode}_evaluation.csv"

        with path.open() as f:
            rows = list(csv.DictReader(f))

        ids = [r["case_id"] for r in rows]

        assert len(rows) == 180, path
        assert len(set(ids)) == 180, path
        assert set(ids) == set(truth), path

        counts = Counter()

        for row in rows:

            case_id = row["case_id"]
            reference = truth[case_id]

            expected = row.get(
                "expected_label",
                row.get("ground_truth")
            )

            predicted = row.get(
                "predicted_label",
                row.get("prediction")
            )

            reported = row.get(
                "result",
                row.get("classification")
            )

            assert expected == reference["expected_label"]
            assert predicted in {"safe", "unsafe"}
            assert row["language"] == reference["language"]
            assert row["framework"] == reference["framework"]

            if expected == "unsafe":
                result = "TP" if predicted == "unsafe" else "FN"
            else:
                result = "FP" if predicted == "unsafe" else "TN"

            assert result == reported, (tool, mode, case_id)

            counts[result] += 1

            combined.append({
                "tool": tool,
                "mode": mode,
                "case_id": case_id,
                "language": reference["language"],
                "framework": reference["framework"],
                "pattern": reference["pattern"],
                "ground_truth": expected,
                "prediction": predicted,
                "classification": result
            })

        tp = counts["TP"]
        tn = counts["TN"]
        fp = counts["FP"]
        fn = counts["FN"]

        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0

        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall else 0
        )

        accuracy = (tp + tn) / len(rows)

        summary.append({
            "Tool": tool,
            "Mode": mode,
            "Total": len(rows),
            "TP": tp,
            "TN": tn,
            "FP": fp,
            "FN": fn,
            "Precision": round(precision * 100, 2),
            "Recall": round(recall * 100, 2),
            "F1-score": round(f1 * 100, 2),
            "Accuracy": round(accuracy * 100, 2)
        })


def save_csv(path, rows):

    with path.open("w", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)


assert len(summary) == 8
assert len(combined) == 1440

save_csv(
    tables / "rq1_performance_comparison.csv",
    summary
)

save_csv(
    processed / "all_tools_evaluation.csv",
    combined
)

print("=== RQ1 FULL PERFORMANCE COMPARISON ===")

for row in summary:

    print(
        f"{row['Tool']:10} "
        f"{row['Mode']:9} "
        f"Precision={row['Precision']:.2f}% "
        f"Recall={row['Recall']:.2f}% "
        f"F1={row['F1-score']:.2f}% "
        f"Accuracy={row['Accuracy']:.2f}%"
    )

print("\nTotal configurations:", len(summary))
print("Total evaluated predictions:", len(combined))
print("Ground truth consistency: PASSED")
print("Classification consistency: PASSED")
print("COMPARATIVE EVALUATION: PASSED")

print("\nResults saved successfully.")
