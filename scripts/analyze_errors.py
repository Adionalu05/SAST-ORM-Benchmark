import argparse
import csv
from pathlib import Path
from collections import Counter

parser = argparse.ArgumentParser()
parser.add_argument("--dataset", default="pilot")
args = parser.parse_args()

dataset = Path(args.dataset)
base = dataset / "results"
output = base / "comparison"
output.mkdir(parents=True, exist_ok=True)

with open(dataset / "labels.csv", newline="") as f:
    labels = {
        row["case_id"]: row
        for row in csv.DictReader(f)
    }

tools = ["semgrep", "opengrep", "sonarqube", "joern"]

errors = []
pattern_counts = Counter()
framework_counts = Counter()
case_counts = Counter()

for tool in tools:

    for mode in ["default", "tuned"]:

        actual_mode = mode

        if tool == "joern" and mode == "default":
            actual_mode = "baseline"

        path = base / tool / f"{actual_mode}_evaluation.csv"

        with open(path, newline="") as f:
            rows = list(csv.DictReader(f))

        ids = [row["case_id"] for row in rows]

        if len(ids) != len(set(ids)) or set(ids) != set(labels):
            raise ValueError(f"Invalid case coverage: {path}")

        for row in rows:

            case = labels[row["case_id"]]
            expected = case["expected_label"]
            predicted = row["prediction"]

            if expected not in ("safe", "unsafe"):
                raise ValueError("Invalid ground truth")

            if predicted not in ("safe", "unsafe"):
                raise ValueError("Invalid prediction")

            if expected == predicted:
                continue

            error = "FN" if expected == "unsafe" else "FP"

            errors.append({
                "Tool": tool,
                "Mode": actual_mode,
                "Case_ID": case["case_id"],
                "Language": case["language"],
                "Framework": case["framework"],
                "CWE": case["cwe"],
                "Pattern": case["pattern"],
                "Ground_Truth": expected,
                "Prediction": predicted,
                "Error": error
            })

            pattern_counts[
                mode, case["pattern"], error
            ] += 1

            framework_counts[
                mode, case["framework"], error
            ] += 1

            case_counts[
                mode, case["case_id"], error
            ] += 1


def save_csv(filename, fields, rows):

    path = output / filename

    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved: {path}")


save_csv(
    "error_catalogue.csv",
    [
        "Tool", "Mode", "Case_ID", "Language",
        "Framework", "CWE", "Pattern",
        "Ground_Truth", "Prediction", "Error"
    ],
    errors
)

for filename, field, counts in [
    ("errors_by_pattern.csv", "Pattern", pattern_counts),
    ("errors_by_framework.csv", "Framework", framework_counts),
    ("errors_by_case.csv", "Case_ID", case_counts)
]:

    summary = []

    for (mode, value, error), count in sorted(counts.items()):

        summary.append({
            "Mode": mode,
            field: value,
            "Error": error,
            "Count": count
        })

    save_csv(
        filename,
        ["Mode", field, "Error", "Count"],
        summary
    )

print("\n=== RQ3 ERROR ANALYSIS ===")
print(f"Total test cases: {len(labels)}")
print(f"Total errors: {len(errors)}")

fp = sum(e["Error"] == "FP" for e in errors)
fn = sum(e["Error"] == "FN" for e in errors)

print(f"False Positives: {fp}")
print(f"False Negatives: {fn}")

baseline_errors = sum(
    e["Mode"] in ("default", "baseline")
    for e in errors
)

tuned_errors = sum(
    e["Mode"] == "tuned"
    for e in errors
)

print(f"Default/Baseline errors: {baseline_errors}")
print(f"Tuned errors: {tuned_errors}")

reduction = (
    (baseline_errors - tuned_errors) / baseline_errors * 100
    if baseline_errors else 0
)

print(f"Error reduction: {reduction:.2f}%")
print("\nRQ3 analysis completed successfully.")
