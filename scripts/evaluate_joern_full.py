import argparse
import csv
from pathlib import Path
from collections import Counter

parser = argparse.ArgumentParser()

parser.add_argument(
    "--mode",
    choices=["baseline", "tuned"],
    required=True
)

args = parser.parse_args()
mode = args.mode

root = Path(__file__).resolve().parents[1]

labels_file = root / "ground_truth/labels.csv"
raw_dir = root / "results/raw/joern"
output_dir = root / "results/processed/joern"

output_dir.mkdir(parents=True, exist_ok=True)

with labels_file.open() as f:
    labels = list(csv.DictReader(f))

assert len(labels) == 180
assert len({r["case_id"] for r in labels}) == 180

known_paths = {r["file_path"] for r in labels}

findings = set()

for language in ["python", "javascript", "java"]:

    expected = {
        r["file_path"]
        for r in labels
        if r["language"].lower() == language
    }

    coverage_file = raw_dir / f"{language}_coverage.txt"

    covered = {
        f"{language}/{line.strip()}"
        for line in coverage_file.read_text().splitlines()
        if line.strip() and line.strip() not in {"N/A", "<unknown>"}
   }

    if expected != covered:
        raise ValueError(
            f"Coverage mismatch: {language}"
        )

    path = raw_dir / f"{language}_{mode}.txt"

    with path.open() as f:
        for line in f:
            line = line.strip()

            if line:
                findings.add(f"{language}/{line}")

unknown = findings - known_paths

if unknown:
    raise ValueError(f"Unmatched findings: {unknown}")

evaluation = []

for case in labels:

    expected = case["expected_label"]

    prediction = (
        "unsafe"
        if case["file_path"] in findings
        else "safe"
    )

    if expected == "unsafe" and prediction == "unsafe":
        classification = "TP"

    elif expected == "safe" and prediction == "safe":
        classification = "TN"

    elif expected == "safe" and prediction == "unsafe":
        classification = "FP"

    else:
        classification = "FN"

    evaluation.append({
        "case_id": case["case_id"],
        "language": case["language"],
        "framework": case["framework"],
        "file_path": case["file_path"],
        "pattern": case["pattern"],
        "ground_truth": expected,
        "prediction": prediction,
        "classification": classification
    })


def calculate_metrics(rows):

    counts = Counter(
        r["classification"] for r in rows
    )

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
        "total_cases": len(rows),
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "precision": round(precision, 6),
        "recall": round(recall, 6),
        "f1_score": round(f1, 6),
        "accuracy": round(accuracy, 6)
    }


def save_csv(path, rows):

    with path.open("w", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)


metrics = calculate_metrics(evaluation)

save_csv(
    output_dir / f"{mode}_evaluation.csv",
    evaluation
)

for group in ["language", "framework"]:

    grouped = []

    for name in sorted({r[group] for r in evaluation}):

        subset = [
            r for r in evaluation
            if r[group] == name
        ]

        grouped.append({
            group: name,
            **calculate_metrics(subset)
        })

    save_csv(
        output_dir / f"{mode}_by_{group}.csv",
        grouped
    )

report = f"""=== JOERN FULL BENCHMARK - {mode.upper()} ===

Total cases: {len(labels)}
Covered files: {len(known_paths)}
Unique detected files: {len(findings)}

Confusion Matrix:
TP: {metrics['TP']}
TN: {metrics['TN']}
FP: {metrics['FP']}
FN: {metrics['FN']}

Performance Metrics:
Precision: {metrics['precision']:.2%}
Recall: {metrics['recall']:.2%}
F1-score: {metrics['f1_score']:.2%}
Accuracy: {metrics['accuracy']:.2%}
"""

print(report)

(output_dir / f"{mode}_metrics.txt").write_text(report)

print("Evaluation saved successfully.")
