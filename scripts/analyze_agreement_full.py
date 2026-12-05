import csv
from pathlib import Path
from collections import defaultdict
from itertools import combinations

root = Path(__file__).resolve().parents[1]

source = root / "results/processed/all_tools_evaluation.csv"

with source.open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 1440

predictions = defaultdict(dict)

for row in rows:

    mode = row["mode"]

    if mode == "baseline":
        mode = "default"

    key = (mode, row["tool"])
    case_id = row["case_id"]

    assert case_id not in predictions[key]
    assert row["prediction"] in {"safe", "unsafe"}

    predictions[key][case_id] = row["prediction"]

tools = [
    "Semgrep",
    "Opengrep",
    "SonarQube",
    "Joern"
]

output = []

for mode in ["default", "tuned"]:

    print(f"\n=== {mode.upper()} AGREEMENT ===")

    for tool_a, tool_b in combinations(tools, 2):

        a = predictions[(mode, tool_a)]
        b = predictions[(mode, tool_b)]

        assert len(a) == len(b) == 180
        assert set(a) == set(b)

        ids = sorted(a)

        n = len(ids)

        both_positive = sum(
            a[i] == "unsafe" and b[i] == "unsafe"
            for i in ids
        )

        both_negative = sum(
            a[i] == "safe" and b[i] == "safe"
            for i in ids
        )

        agreement = both_positive + both_negative

        disagreement = n - agreement

        observed = agreement / n

        positive_a = sum(
            a[i] == "unsafe" for i in ids
        ) / n

        positive_b = sum(
            b[i] == "unsafe" for i in ids
        ) / n

        expected = (
            positive_a * positive_b
            + (1 - positive_a) * (1 - positive_b)
        )

        kappa = (
            (observed - expected) / (1 - expected)
            if expected != 1 else None
        )

        union = both_positive + disagreement

        jaccard = (
            both_positive / union
            if union else None
        )

        result = {
            "Mode": mode,
            "Tool_A": tool_a,
            "Tool_B": tool_b,
            "Total": n,
            "Both_Positive": both_positive,
            "Both_Negative": both_negative,
            "Agreement_Count": agreement,
            "Disagreement_Count": disagreement,
            "Agreement_Percent": round(observed * 100, 2),
            "Cohen_Kappa": round(kappa, 4)
                if kappa is not None else "NA",
            "Jaccard": round(jaccard, 4)
                if jaccard is not None else "NA"
        }

        output.append(result)

        print(
            f"{tool_a:10} vs {tool_b:10} "
            f"Agreement={observed:.2%} "
            f"Kappa={result['Cohen_Kappa']} "
            f"Jaccard={result['Jaccard']} "
            f"Disagreements={disagreement}"
        )

assert len(output) == 12

path = root / "tables/rq2_pairwise_agreement.csv"

with path.open("w", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(output[0].keys())
    )

    writer.writeheader()
    writer.writerows(output)

print("\nTotal pairwise comparisons:", len(output))
print("Case alignment: PASSED")
print("AGREEMENT ANALYSIS: PASSED")
print("Saved:", path)
