import csv
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations

root = Path(__file__).resolve().parents[1]

source = root / "results/processed/all_tools_evaluation.csv"

with source.open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 1440

predictions = defaultdict(dict)
ground_truth = {}

for row in rows:

    mode = row["mode"]

    if mode == "baseline":
        mode = "default"

    tool = row["tool"]
    case_id = row["case_id"]
    truth = row["ground_truth"]

    if case_id in ground_truth:
        assert ground_truth[case_id] == truth

    ground_truth[case_id] = truth

    key = (mode, tool)

    assert case_id not in predictions[key]
    assert row["prediction"] in {"safe", "unsafe"}

    predictions[key][case_id] = row["prediction"]

assert len(ground_truth) == 180

assert Counter(ground_truth.values()) == {
    "safe": 90,
    "unsafe": 90
}

tools = [
    "Semgrep",
    "Opengrep",
    "SonarQube",
    "Joern"
]


def metrics(pred):

    assert set(pred) == set(ground_truth)

    tp = tn = fp = fn = 0

    for case_id, truth in ground_truth.items():

        prediction = pred[case_id]

        if truth == "unsafe":
            if prediction == "unsafe":
                tp += 1
            else:
                fn += 1
        else:
            if prediction == "safe":
                tn += 1
            else:
                fp += 1

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    accuracy = (tp + tn) / len(ground_truth)

    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "Precision": precision * 100,
        "Recall": recall * 100,
        "F1-score": f1 * 100,
        "Accuracy": accuracy * 100
    }


output = []

for mode in ["default", "tuned"]:

    print(f"\n=== {mode.upper()} COMBINATIONS ===")

    for tool_a, tool_b in combinations(tools, 2):

        a = predictions[(mode, tool_a)]
        b = predictions[(mode, tool_b)]

        assert set(a) == set(b) == set(ground_truth)

        ma = metrics(a)
        mb = metrics(b)

        best_f1 = max(ma["F1-score"], mb["F1-score"])

        best_recall = max(ma["Recall"], mb["Recall"])

        best_precision = max(
            ma["Precision"], mb["Precision"]
        )

        for strategy in ["OR", "AND"]:

            combined = {}

            for case_id in ground_truth:

                pa = a[case_id] == "unsafe"
                pb = b[case_id] == "unsafe"

                positive = (
                    pa or pb
                    if strategy == "OR"
                    else pa and pb
                )

                combined[case_id] = (
                    "unsafe" if positive else "safe"
                )

            result = metrics(combined)

            if strategy == "OR":
                assert result["Recall"] >= best_recall

            if strategy == "AND":
                assert result["FP"] <= min(
                    ma["FP"], mb["FP"]
                )

            delta_f1 = result["F1-score"] - best_f1

            delta_recall = result["Recall"] - best_recall

            delta_precision = (
                result["Precision"] - best_precision
            )

            output.append({
                "Mode": mode,
                "Tool_A": tool_a,
                "Tool_B": tool_b,
                "Strategy": strategy,
                "Total": 180,
                **{
                    k: round(v, 2)
                    for k, v in result.items()
                },
                "Delta_Precision_pp": round(delta_precision, 2),
                "Delta_Recall_pp": round(delta_recall, 2),
                "Delta_F1_pp": round(delta_f1, 2)
            })

            print(
                f"{tool_a:10} + {tool_b:10} "
                f"{strategy:3} "
                f"P={result['Precision']:.2f}% "
                f"R={result['Recall']:.2f}% "
                f"F1={result['F1-score']:.2f}% "
                f"DeltaF1={delta_f1:+.2f} pp"
            )

assert len(output) == 24

path = root / "tables/rq2_tool_combinations.csv"

with path.open("w", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(output[0].keys())
    )

    writer.writeheader()
    writer.writerows(output)

print("\n=== BEST COMBINATIONS BY F1 ===")

for mode in ["default", "tuned"]:

    best = max(
        (r for r in output if r["Mode"] == mode),
        key=lambda r: r["F1-score"]
    )

    print(mode, best)

print("\nTotal combinations:", len(output))
print("Ground truth validation: PASSED")
print("Combination validation: PASSED")
print("TOOL COMBINATION ANALYSIS: PASSED")
print("Saved:", path)
