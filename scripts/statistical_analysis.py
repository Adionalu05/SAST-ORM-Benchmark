import csv
from pathlib import Path
from itertools import combinations
from scipy.stats import binomtest
from statsmodels.stats.multitest import multipletests

root = Path(__file__).resolve().parents[1]
base = root / "results/processed"
output = root / "results/statistics"

output.mkdir(parents=True, exist_ok=True)

tools = ["semgrep", "opengrep", "sonarqube", "joern"]

with (root / "ground_truth/labels.csv").open() as f:
    truth = {
        r["case_id"]: r["expected_label"]
        for r in csv.DictReader(f)
    }

assert len(truth) == 180

predictions = {}

for tool in tools:
    for mode in ["default", "tuned"]:

        actual_mode = (
            "baseline"
            if tool == "joern" and mode == "default"
            else mode
        )

        path = base / tool / f"{actual_mode}_evaluation.csv"

        with path.open() as f:
            rows = list(csv.DictReader(f))

        assert len(rows) == 180

        values = {}

        for row in rows:
            case = row["case_id"]

            expected = row.get(
                "expected_label",
                row.get("ground_truth")
            )

            predicted = row.get(
                "predicted_label",
                row.get("prediction")
            )

            assert case not in values
            assert expected == truth[case]
            assert predicted in {"safe", "unsafe"}

            values[case] = predicted == expected

        assert values.keys() == truth.keys()

        predictions[(tool, mode)] = values

results = []


def compare(group, first, second):

    a = predictions[first]
    b = predictions[second]

    both_correct = 0
    only_a = 0
    only_b = 0
    both_wrong = 0

    for case in truth:

        if a[case] and b[case]:
            both_correct += 1

        elif a[case] and not b[case]:
            only_a += 1

        elif not a[case] and b[case]:
            only_b += 1

        else:
            both_wrong += 1

    discordant = only_a + only_b

    p = (
        binomtest(
            only_a,
            discordant,
            p=0.5,
            alternative="two-sided"
        ).pvalue
        if discordant else 1.0
    )

    results.append({
        "Group": group,
        "Configuration_A": "_".join(first),
        "Configuration_B": "_".join(second),
        "Total": len(truth),
        "Both_correct": both_correct,
        "Only_A_correct": only_a,
        "Only_B_correct": only_b,
        "Both_wrong": both_wrong,
        "Accuracy_difference_pp":
            round((only_a - only_b) / len(truth) * 100, 4),
        "P_value": p
    })


for mode in ["default", "tuned"]:

    for a, b in combinations(tools, 2):

        compare(
            mode,
            (a, mode),
            (b, mode)
        )


for tool in tools:

    compare(
        "default_vs_tuned",
        (tool, "default"),
        (tool, "tuned")
    )


assert len(results) == 16

reject, adjusted, _, _ = multipletests(
    [r["P_value"] for r in results],
    alpha=0.05,
    method="holm"
)

print("=== MCNEMAR STATISTICAL ANALYSIS ===")
print("Cases:", len(truth))
print("Configurations:", len(predictions))
print("Comparisons:", len(results))
print("Alpha: 0.05")
print("Correction: Holm\n")

for row, p_adj, significant in zip(
    results, adjusted, reject
):

    row["Adjusted_P_value"] = float(p_adj)
    row["Significant"] = bool(significant)

    print(
        f'{row["Configuration_A"]} vs '
        f'{row["Configuration_B"]} | '
        f'p={row["P_value"]:.6f} | '
        f'Holm p={p_adj:.6f} | '
        f'Significant={bool(significant)}'
    )

path = output / "mcnemar_results.csv"

with path.open("w", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(results[0].keys())
    )

    writer.writeheader()
    writer.writerows(results)

print("\nSignificant comparisons:", sum(reject))
print("Ground truth validation: PASSED")
print("STATISTICAL ANALYSIS: PASSED")
print("Results saved:", path)
