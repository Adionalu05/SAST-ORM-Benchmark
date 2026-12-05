import csv
from pathlib import Path
from collections import Counter, defaultdict

root = Path(__file__).resolve().parents[1]

source = root / "results/processed/all_tools_evaluation.csv"
tables = root / "tables"

with source.open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 1440

assert len({
    (r["tool"], r["mode"], r["case_id"])
    for r in rows
}) == 1440

errors = [
    r for r in rows
    if r["classification"] in {"FP", "FN"}
]

assert all(
    r["ground_truth"] != r["prediction"]
    for r in errors
)


def save_csv(path, data, fields=None):

    if fields is None:
        fields = list(data[0].keys())

    with path.open("w", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(data)


save_csv(
    tables / "rq3_all_errors.csv",
    errors,
    list(rows[0].keys())
)

groups = defaultdict(list)

for row in rows:

    key = (
        row["tool"],
        row["mode"],
        row["language"],
        row["framework"],
        row["pattern"]
    )

    groups[key].append(row)

pattern_summary = []

for key, group in sorted(groups.items()):

    tool, mode, language, framework, pattern = key

    counts = Counter(
        r["classification"] for r in group
    )

    tp = counts["TP"]
    tn = counts["TN"]
    fp = counts["FP"]
    fn = counts["FN"]

    unsafe = tp + fn
    safe = tn + fp

    pattern_summary.append({
        "Tool": tool,
        "Mode": mode,
        "Language": language,
        "Framework": framework,
        "Pattern": pattern,
        "Total": len(group),
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "FNR_Percent": round(
            fn / unsafe * 100, 2
        ) if unsafe else "NA",
        "FPR_Percent": round(
            fp / safe * 100, 2
        ) if safe else "NA"
    })

save_csv(
    tables / "rq3_pattern_errors.csv",
    pattern_summary
)

case_groups = defaultdict(list)

for row in rows:

    mode = row["mode"]

    if mode == "baseline":
        mode = "default"

    key = (mode, row["case_id"])

    case_groups[key].append(row)

assert len(case_groups) == 360

case_summary = []

for (mode, case_id), group in sorted(case_groups.items()):

    assert len(group) == 4
    assert len({r["tool"] for r in group}) == 4
    assert len({r["ground_truth"] for r in group}) == 1

    reference = group[0]

    predictions = {
        r["tool"]: r["prediction"]
        for r in group
    }

    error_count = sum(
        r["classification"] in {"FP", "FN"}
        for r in group
    )

    case_summary.append({
        "Mode": mode,
        "Case_ID": case_id,
        "Language": reference["language"],
        "Framework": reference["framework"],
        "Pattern": reference["pattern"],
        "Ground_Truth": reference["ground_truth"],
        "Semgrep": predictions["Semgrep"],
        "Opengrep": predictions["Opengrep"],
        "SonarQube": predictions["SonarQube"],
        "Joern": predictions["Joern"],
        "Error_Count": error_count
    })

save_csv(
    tables / "rq3_case_level_errors.csv",
    case_summary
)

consistent_errors = [
    r for r in case_summary
    if r["Error_Count"] == 4
]

save_csv(
    tables / "rq3_consistent_errors.csv",
    consistent_errors,
    list(case_summary[0].keys())
)

print("=== RQ3 ERROR AND PATTERN ANALYSIS ===")

print("Total predictions:", len(rows))

print("Total errors:", len(errors))

print("False Positives:", sum(
    r["classification"] == "FP"
    for r in errors
))

print("False Negatives:", sum(
    r["classification"] == "FN"
    for r in errors
))

print("Pattern groups:", len(pattern_summary))

print("Case-mode groups:", len(case_summary))

for mode in ["default", "tuned"]:

    selected = [
        r for r in consistent_errors
        if r["Mode"] == mode
    ]

    missed = [
        r for r in selected
        if r["Ground_Truth"] == "unsafe"
    ]

    false_alarms = [
        r for r in selected
        if r["Ground_Truth"] == "safe"
    ]

    print(f"\n=== {mode.upper()} ===")

    print("Missed by all tools:", len(missed))

    print("Falsely reported by all tools:",
          len(false_alarms))

    print("\nMissed patterns:")

    for row in missed:

        print(
            row["Case_ID"],
            row["Framework"],
            row["Pattern"]
        )

    print("\nFalse alarm patterns:")

    for row in false_alarms:

        print(
            row["Case_ID"],
            row["Framework"],
            row["Pattern"]
        )

print("\nERROR AND PATTERN ANALYSIS: PASSED")
print("Results saved successfully.")
