import argparse
import csv
import json
import re
from pathlib import Path
from collections import Counter

parser = argparse.ArgumentParser()
parser.add_argument(
    "--mode",
    choices=["default", "tuned"],
    required=True
)
args = parser.parse_args()
mode = args.mode

root = Path(__file__).resolve().parents[1]

labels_file = root / "ground_truth/labels.csv"
results_file = root / f"results/raw/opengrep/{mode}.json"

output_dir = root / "results/processed/opengrep"
output_dir.mkdir(parents=True, exist_ok=True)

with labels_file.open() as f:
    labels = list(csv.DictReader(f))

with results_file.open() as f:
    results = json.load(f)


def normalize(path):
    path = Path(path)

    if path.is_absolute() and path.parts[1:2] == ("src",):
        path = Path(*path.parts[2:])

    return (root / path).resolve()


expected_files = {
    normalize("benchmark/" + row["file_path"])
    for row in labels
}

scanned_files = {
    normalize(path)
    for path in results["paths"]["scanned"]
}

if len(labels) != 180 or len(expected_files) != 180:
    raise SystemExit("ERROR: Invalid dataset size")

if results["errors"]:
    raise SystemExit("ERROR: Scan contains errors")

if expected_files != scanned_files:
    raise SystemExit("ERROR: Scanned files do not match dataset")

detected_files = set()
cwe_findings = 0

for finding in results["results"]:
    metadata = finding["extra"].get("metadata", {})
    cwe = str(metadata.get("cwe", ""))

    if re.search(r"\bCWE-89\b", cwe):
        detected_files.add(normalize(finding["path"]))
        cwe_findings += 1

if not detected_files.issubset(expected_files):
    raise SystemExit("ERROR: Unexpected finding paths")

evaluation = []

for row in labels:
    path = normalize("benchmark/" + row["file_path"])

    expected = row["expected_label"]
    predicted = "unsafe" if path in detected_files else "safe"

    if expected not in ("safe", "unsafe"):
        raise SystemExit("ERROR: Invalid ground truth label")

    if expected == "unsafe" and predicted == "unsafe":
        outcome = "TP"
    elif expected == "safe" and predicted == "safe":
        outcome = "TN"
    elif expected == "safe" and predicted == "unsafe":
        outcome = "FP"
    else:
        outcome = "FN"

    evaluation.append({
        "case_id": row["case_id"],
        "language": row["language"],
        "framework": row["framework"],
        "expected_label": expected,
        "predicted_label": predicted,
        "result": outcome
    })


def calculate_metrics(rows):
    counts = Counter(r["result"] for r in rows)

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

    accuracy = (tp + tn) / len(rows) if rows else 0

    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1,
        "Accuracy": accuracy
    }


metrics = calculate_metrics(evaluation)

output = [
    f"=== OPENGREP FULL BENCHMARK - {mode.upper()} ===",
    f"Total cases: {len(labels)}",
    f"Scanned files: {len(scanned_files)}",
    f"Total findings: {len(results['results'])}",
    f"CWE-89 findings: {cwe_findings}",
    f"Unique detected files: {len(detected_files)}",
    "",
    "Confusion Matrix:"
]

for key in ["TP", "TN", "FP", "FN"]:
    output.append(f"{key}: {metrics[key]}")

output.append("\nPerformance Metrics:")

for key in ["Precision", "Recall", "F1-score", "Accuracy"]:
    output.append(f"{key}: {metrics[key]:.2%}")

report = "\n".join(output)

print(report)

with (output_dir / f"{mode}_metrics.txt").open("w") as f:
    f.write(report + "\n")

with (output_dir / f"{mode}_evaluation.csv").open(
    "w", newline=""
) as f:
    writer = csv.DictWriter(
        f, fieldnames=list(evaluation[0].keys())
    )
    writer.writeheader()
    writer.writerows(evaluation)

for group in ["language", "framework"]:
    grouped = []

    for name in sorted({r[group] for r in evaluation}):
        subset = [r for r in evaluation if r[group] == name]

        grouped.append({
            group: name,
            "Total": len(subset),
            **calculate_metrics(subset)
        })

    with (output_dir / f"{mode}_by_{group}.csv").open(
        "w", newline=""
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=list(grouped[0].keys())
        )
        writer.writeheader()
        writer.writerows(grouped)

print("\nEvaluation saved successfully.")
