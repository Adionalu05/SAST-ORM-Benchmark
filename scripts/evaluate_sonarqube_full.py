
import csv
import json
import argparse
from pathlib import Path
from collections import Counter

parser = argparse.ArgumentParser()
parser.add_argument(
    "--mode",
    choices=["default", "tuned"],
    required=True
)
args = parser.parse_args()

root = Path(__file__).resolve().parents[1]
mode = args.mode

raw = root / "results/raw/sonarqube"
output = root / "results/processed/sonarqube"
output.mkdir(parents=True, exist_ok=True)

with open(root / "ground_truth/labels.csv") as f:
    labels = list(csv.DictReader(f))

assert len(labels) == 180
assert len({r["case_id"] for r in labels}) == 180

expected_files = {r["file_path"] for r in labels}

findings = []

for category in ("issues", "hotspots"):
    with open(raw / f"{mode}_{category}.json") as f:
        data = json.load(f)

    records = data[category]
    total = data.get("paging", {}).get(
        "total", data.get("total")
    )

    if total != len(records):
        raise SystemExit(f"Incomplete export: {category}")

    findings.extend(records)

sql_rules = {"S2077", "S3649"}

detected = set()
relevant_findings = 0

for finding in findings:
    rule = finding.get(
        "rule", finding.get("ruleKey", "")
    )

    rule_id = rule.split(":")[-1]

    if rule_id not in sql_rules:
        continue

    component = finding["component"]
    file_path = component.split(":", 1)[-1]

    if file_path not in expected_files:
        raise SystemExit(
            f"Unexpected finding path: {file_path}"
        )

    detected.add(file_path)
    relevant_findings += 1

rows = []

for case in labels:
    expected = case["expected_label"]

    prediction = (
        "unsafe"
        if case["file_path"] in detected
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

    rows.append({
        "case_id": case["case_id"],
        "language": case["language"],
        "framework": case["framework"],
        "ground_truth": expected,
        "prediction": prediction,
        "classification": classification
    })


def calculate_metrics(records):
    counts = Counter(
        r["classification"] for r in records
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

    accuracy = (tp + tn) / len(records)

    return {
        "total": len(records),
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "accuracy": accuracy
    }


def write_csv(path, records):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=list(records[0].keys())
        )
        writer.writeheader()
        writer.writerows(records)


write_csv(
    output / f"{mode}_evaluation.csv",
    rows
)

for field in ("language", "framework"):
    grouped = []

    for name in sorted({r[field] for r in rows}):
        subset = [
            r for r in rows if r[field] == name
        ]

        grouped.append({
            field: name,
            **calculate_metrics(subset)
        })

    write_csv(
        output / f"{mode}_by_{field}.csv",
        grouped
    )

m = calculate_metrics(rows)

report = f"""=== SONARQUBE FULL BENCHMARK - {mode.upper()} ===
Total cases: {len(labels)}
Total findings: {len(findings)}
SQL-related findings: {relevant_findings}
Unique detected files: {len(detected)}

Confusion Matrix:
TP: {m['TP']}
TN: {m['TN']}
FP: {m['FP']}
FN: {m['FN']}

Performance Metrics:
Precision: {m['precision']:.2%}
Recall: {m['recall']:.2%}
F1-score: {m['f1_score']:.2%}
Accuracy: {m['accuracy']:.2%}
"""

print(report)

(output / f"{mode}_metrics.txt").write_text(
    report, encoding="utf-8"
)

print("Evaluation saved successfully.")
