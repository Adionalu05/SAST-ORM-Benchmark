import csv
from pathlib import Path
from collections import Counter, defaultdict

root = Path(__file__).resolve().parents[1]

source = root / "results/processed/all_tools_evaluation.csv"
tables = root / "tables"

tables.mkdir(parents=True, exist_ok=True)

with source.open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 1440

assert len({
    (r["tool"], r["mode"], r["case_id"])
    for r in rows
}) == 1440


def calculate_metrics(group):

    counts = Counter(
        r["classification"] for r in group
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

    accuracy = (tp + tn) / len(group)

    return {
        "Total": len(group),
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "Precision": round(precision * 100, 2),
        "Recall": round(recall * 100, 2),
        "F1-score": round(f1 * 100, 2),
        "Accuracy": round(accuracy * 100, 2)
    }


def analyze_groups(dimension):

    groups = defaultdict(list)

    for row in rows:

        key = (
            row["tool"],
            row["mode"],
            row[dimension]
        )

        groups[key].append(row)

    output = []

    expected_size = (
        60 if dimension == "language" else 30
    )

    for (tool, mode, name), group in sorted(groups.items()):

        assert len(group) == expected_size

        assert len({
            r["case_id"] for r in group
        }) == expected_size

        assert Counter(
            r["ground_truth"] for r in group
        ) == {
            "safe": expected_size // 2,
            "unsafe": expected_size // 2
        }

        output.append({
            "Tool": tool,
            "Mode": mode,
            dimension.capitalize(): name,
            **calculate_metrics(group)
        })

    expected_groups = (
        24 if dimension == "language" else 48
    )

    assert len(output) == expected_groups

    path = tables / f"rq1_performance_by_{dimension}.csv"

    with path.open("w", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=list(output[0].keys())
        )

        writer.writeheader()
        writer.writerows(output)

    print(f"\n=== PERFORMANCE BY {dimension.upper()} ===")

    for row in output:

        print(
            f"{row['Tool']:10} "
            f"{row['Mode']:9} "
            f"{row[dimension.capitalize()]:15} "
            f"P={row['Precision']:.2f}% "
            f"R={row['Recall']:.2f}% "
            f"F1={row['F1-score']:.2f}%"
        )

    print("\nTotal groups:", len(output))
    print("Group validation: PASSED")
    print("Saved:", path.name)


analyze_groups("language")
analyze_groups("framework")

print("\nGROUP PERFORMANCE ANALYSIS: PASSED")

