import argparse
import csv
from pathlib import Path
from itertools import combinations

parser = argparse.ArgumentParser()
parser.add_argument("--dataset", default="pilot")
args = parser.parse_args()

dataset = Path(args.dataset)
base = dataset / "results"
output = base / "comparison"
output.mkdir(parents=True, exist_ok=True)

tools = ["semgrep", "opengrep", "sonarqube", "joern"]

with open(dataset / "labels.csv", newline="") as f:
    truth = {
        row["case_id"]: row["expected_label"]
        for row in csv.DictReader(f)
    }

def load_predictions(tool, mode):

    actual_mode = mode

    if tool == "joern" and mode == "default":
        actual_mode = "baseline"

    path = base / tool / f"{actual_mode}_evaluation.csv"

    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))

    predictions = {
        row["case_id"]: row["prediction"]
        for row in rows
    }

    if len(rows) != len(predictions):
        raise ValueError(f"Duplicate cases: {path}")

    if set(predictions) != set(truth):
        raise ValueError(f"Case mismatch: {path}")

    if not all(p in ("safe", "unsafe")
               for p in predictions.values()):
        raise ValueError(f"Invalid prediction: {path}")

    return predictions


def metrics(predictions):

    tp = tn = fp = fn = 0

    for case, expected in truth.items():

        predicted = predictions[case]

        if expected == "unsafe":
            if predicted == "unsafe":
                tp += 1
            else:
                fn += 1
        else:
            if predicted == "safe":
                tn += 1
            else:
                fp += 1

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    accuracy = (tp + tn) / len(truth)

    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "Precision": round(precision * 100, 2),
        "Recall": round(recall * 100, 2),
        "F1-score": round(f1 * 100, 2),
        "Accuracy": round(accuracy * 100, 2)
    }


agreement_rows = []
combined_rows = []

for mode in ["default", "tuned"]:

    predictions = {
        tool: load_predictions(tool, mode)
        for tool in tools
    }

    for tool_a, tool_b in combinations(tools, 2):

        a = predictions[tool_a]
        b = predictions[tool_b]

        n = len(truth)

        observed = sum(
            a[c] == b[c] for c in truth
        ) / n

        a_positive = sum(
            p == "unsafe" for p in a.values()
        ) / n

        b_positive = sum(
            p == "unsafe" for p in b.values()
        ) / n

        expected = (
            a_positive * b_positive
            + (1 - a_positive) * (1 - b_positive)
        )

        kappa = (
            (observed - expected) / (1 - expected)
            if expected != 1 else None
        )

        positive_a = {
            c for c in truth if a[c] == "unsafe"
        }

        positive_b = {
            c for c in truth if b[c] == "unsafe"
        }

        union = positive_a | positive_b
        intersection = positive_a & positive_b

        jaccard = (
            len(intersection) / len(union)
            if union else 1
        )

        agreement_rows.append({
            "Mode": mode,
            "Tool_A": tool_a,
            "Tool_B": tool_b,
            "Agreement": round(observed * 100, 2),
            "Cohen_Kappa": (
                round(kappa, 4)
                if kappa is not None else "NA"
            ),
            "Jaccard": round(jaccard, 4)
        })

        for strategy, detected in [
            ("OR", union),
            ("AND", intersection)
        ]:

            combined = {
                c: "unsafe" if c in detected else "safe"
                for c in truth
            }

            combined_rows.append({
                "Mode": mode,
                "Tool_A": tool_a,
                "Tool_B": tool_b,
                "Strategy": strategy,
                **metrics(combined)
            })


def save_csv(filename, rows):

    path = output / filename

    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved: {path}")


save_csv("tool_agreement.csv", agreement_rows)
save_csv("combined_detection.csv", combined_rows)

print("\n=== RQ2 ANALYSIS COMPLETED ===")
print(f"Total test cases: {len(truth)}")
print(f"Pairwise comparisons: {len(agreement_rows)}")
print(f"Combined evaluations: {len(combined_rows)}")
