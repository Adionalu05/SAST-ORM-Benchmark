import csv
import json
import re
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]

labels_file = root / "pilot/labels.csv"
results_file = root / "pilot/results/opengrep/default.json"
output_file = root / "pilot/results/opengrep/default_evaluation.csv"

with labels_file.open() as f:
    labels = list(csv.DictReader(f))

with results_file.open() as f:
    results = json.load(f)

def normalize(path):
    return (root / path).resolve()

expected_files = {
    normalize("pilot/" + row["file_path"])
    for row in labels
}

scanned_files = {
    normalize(path)
    for path in results["paths"]["scanned"]
}

if results["errors"]:
    raise SystemExit("ERROR: Scan contains errors")

if expected_files != scanned_files:
    raise SystemExit("ERROR: Scanned files do not match dataset")

detected_files = set()

for finding in results["results"]:
    metadata = finding["extra"].get("metadata", {})
    cwe = str(metadata.get("cwe", ""))

    if re.search(r"\bCWE-89\b", cwe):
        detected_files.add(normalize(finding["path"]))

counts = Counter()
evaluation = []

for row in labels:
    path = normalize("pilot/" + row["file_path"])
    actual = row["expected_label"]
    detected = path in detected_files

    if actual == "unsafe":
        status = "TP" if detected else "FN"
    else:
        status = "FP" if detected else "TN"

    counts[status] += 1

    evaluation.append({
        "case_id": row["case_id"],
        "language": row["language"],
        "framework": row["framework"],
        "ground_truth": actual,
        "prediction": "unsafe" if detected else "safe",
        "classification": status
    })

tp = counts["TP"]
tn = counts["TN"]
fp = counts["FP"]
fn = counts["FN"]

def divide(a, b):
    return a / b if b else 0

precision = divide(tp, tp + fp)
recall = divide(tp, tp + fn)
f1 = divide(2 * tp, 2 * tp + fp + fn)
accuracy = divide(tp + tn, tp + tn + fp + fn)

print("=== OPENGREP BASELINE EVALUATION ===")
print(f"Total cases: {len(labels)}")
print(f"Total findings: {len(results['results'])}")

print("\nConfusion Matrix:")
print(f"TP: {tp}")
print(f"TN: {tn}")
print(f"FP: {fp}")
print(f"FN: {fn}")

print("\nPerformance Metrics:")
print(f"Precision: {precision:.2%}")
print(f"Recall: {recall:.2%}")
print(f"F1-score: {f1:.2%}")
print(f"Accuracy: {accuracy:.2%}")

with output_file.open("w", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(evaluation[0].keys())
    )
    writer.writeheader()
    writer.writerows(evaluation)

print("\nEvaluation saved successfully.")
