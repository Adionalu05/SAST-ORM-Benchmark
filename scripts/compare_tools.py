import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--dataset", default="pilot")
args = parser.parse_args()

dataset = Path(args.dataset)
base = dataset / "results"
output = base / "comparison"
output.mkdir(parents=True, exist_ok=True)

tools = {
    "Semgrep": ("semgrep", ["default", "tuned"]),
    "Opengrep": ("opengrep", ["default", "tuned"]),
    "SonarQube": ("sonarqube", ["default", "tuned"]),
    "Joern": ("joern", ["baseline", "tuned"])
}

with open(dataset / "labels.csv", newline="") as f:
    labels = {
        row["case_id"]: row["expected_label"]
        for row in csv.DictReader(f)
    }

results = []

for tool, (folder, modes) in tools.items():
    for mode in modes:

        path = base / folder / f"{mode}_evaluation.csv"

        with open(path, newline="") as f:
            rows = list(csv.DictReader(f))

        ids = [row["case_id"] for row in rows]

        if len(ids) != len(set(ids)) or set(ids) != set(labels):
            raise ValueError(f"Invalid case coverage: {path}")

        counts = {"TP": 0, "TN": 0, "FP": 0, "FN": 0}

        for row in rows:
            expected = labels[row["case_id"]]
            predicted = row["prediction"]

            if predicted not in ("safe", "unsafe"):
                raise ValueError(f"Invalid prediction: {row}")

            if expected == "unsafe":
                category = "TP" if predicted == "unsafe" else "FN"
            elif expected == "safe":
                category = "FP" if predicted == "unsafe" else "TN"
            else:
                raise ValueError(f"Invalid ground truth: {row}")

            counts[category] += 1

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

        results.append({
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

path = output / "performance_comparison.csv"

with open(path, "w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

print("=== COMPARATIVE PERFORMANCE EVALUATION ===")

for row in results:
    print(
        f"{row['Tool']:12} "
        f"{row['Mode']:9} "
        f"TP={row['TP']} "
        f"TN={row['TN']} "
        f"FP={row['FP']} "
        f"FN={row['FN']} "
        f"Precision={row['Precision']:.2f}% "
        f"Recall={row['Recall']:.2f}% "
        f"F1={row['F1-score']:.2f}% "
        f"Accuracy={row['Accuracy']:.2f}%"
    )

print(f"\nResults saved to: {path}")
