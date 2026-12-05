import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument(
    "--mode",
    choices=["baseline", "tuned"],
    required=True
)
parser.add_argument("--dataset", default="pilot")
args = parser.parse_args()

dataset = Path(args.dataset)
base = dataset / "results" / "joern"
mode = args.mode

with open(dataset / "labels.csv", newline="") as f:
    labels = list(csv.DictReader(f))

findings = set()

for language in ["python", "javascript", "java"]:
    path = base / "automated" / f"{language}_{mode}.txt"

    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                findings.add(f"{language}/{line}")

known_paths = {case["file_path"] for case in labels}

unknown = findings - known_paths

if unknown:
    raise ValueError(f"Unmatched findings: {unknown}")

TP = TN = FP = FN = 0
rows = []

for case in labels:
    expected = case["expected_label"]

    prediction = (
        "unsafe"
        if case["file_path"] in findings
        else "safe"
    )

    if expected == "unsafe" and prediction == "unsafe":
        classification = "TP"
        TP += 1

    elif expected == "safe" and prediction == "safe":
        classification = "TN"
        TN += 1

    elif expected == "safe" and prediction == "unsafe":
        classification = "FP"
        FP += 1

    else:
        classification = "FN"
        FN += 1

    rows.append([
        case["case_id"],
        case["language"],
        case["framework"],
        expected,
        prediction,
        classification
    ])

precision = TP / (TP + FP) if TP + FP else 0
recall = TP / (TP + FN) if TP + FN else 0

f1 = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

accuracy = (TP + TN) / len(labels)

with open(
    base / f"{mode}_evaluation.csv",
    "w",
    newline=""
) as f:
    writer = csv.writer(f)

    writer.writerow([
        "case_id",
        "language",
        "framework",
        "ground_truth",
        "prediction",
        "classification"
    ])

    writer.writerows(rows)

print(f"=== JOERN {mode.upper()} EVALUATION ===")
print(f"Total cases: {len(labels)}")
print(f"Detected files: {len(findings)}")

print("\nConfusion Matrix:")
print(f"TP: {TP}")
print(f"TN: {TN}")
print(f"FP: {FP}")
print(f"FN: {FN}")

print("\nPerformance Metrics:")
print(f"Precision: {precision:.2%}")
print(f"Recall: {recall:.2%}")
print(f"F1-score: {f1:.2%}")
print(f"Accuracy: {accuracy:.2%}")

print("\nEvaluation saved successfully.")

