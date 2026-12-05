import csv
import json
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--mode", choices=["default", "tuned"],
                    default="default")
parser.add_argument("--dataset", default="pilot")
args = parser.parse_args()

dataset = Path(args.dataset)
base = dataset / "results" / "sonarqube"
mode = args.mode

with open(dataset / "labels.csv") as f:
    labels = list(csv.DictReader(f))

with open(base / f"{mode}_issues.json") as f:
    issues = json.load(f)

with open(base / f"{mode}_hotspots.json") as f:
    hotspots = json.load(f)

findings = issues["issues"] + hotspots["hotspots"]

# SQL-related rules included in the evaluation
sql_rules = {"S2077", "S3649"}

detected = set()
relevant_findings = 0

for finding in findings:
    rule = finding.get("rule", finding.get("ruleKey", ""))
    rule_id = rule.split(":")[-1]

    if rule_id in sql_rules:
        component = finding["component"]
        file_path = component.split(":", 1)[-1]
        detected.add(file_path)
        relevant_findings += 1

TP = TN = FP = FN = 0
rows = []

for case in labels:
    expected = case["expected_label"]
    prediction = (
        "unsafe" if case["file_path"] in detected else "safe"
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

with open(base / f"{mode}_evaluation.csv", "w",
          newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "case_id", "language", "framework",
        "ground_truth", "prediction", "classification"
    ])
    writer.writerows(rows)

print(f"=== SONARQUBE {mode.upper()} EVALUATION ===")
print("Total cases:", len(labels))
print("Total findings:", len(findings))
print("SQL-related findings:", relevant_findings)

print("\nConfusion Matrix:")
print("TP:", TP)
print("TN:", TN)
print("FP:", FP)
print("FN:", FN)

print("\nPerformance Metrics:")
print(f"Precision: {precision:.2%}")
print(f"Recall: {recall:.2%}")
print(f"F1-score: {f1:.2%}")
print(f"Accuracy: {accuracy:.2%}")

print("\nEvaluation saved successfully.")
