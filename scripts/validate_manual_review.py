import csv
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]

original = root / "tables/rq3_stratified_sample.csv"
completed = root / "tables/rq3_manual_review_completed.csv"
output = root / "tables/rq3_root_cause_catalogue.csv"

with original.open() as f:
    sample = list(csv.DictReader(f))

with completed.open() as f:
    reviewed = list(csv.DictReader(f))

assert len(sample) == len(reviewed) == 43

original_map = {r["sample_id"]: r for r in sample}
reviewed_map = {r["sample_id"]: r for r in reviewed}

assert len(original_map) == len(reviewed_map) == 43
assert original_map.keys() == reviewed_map.keys()

review_fields = {
    "review_status",
    "root_cause",
    "manual_explanation",
    "evidence"
}

for row in reviewed:
    source = original_map[row["sample_id"]]

    for field in source:
        if field not in review_fields:
            assert row[field] == source[field], (
                row["sample_id"], field
            )

    for field in review_fields:
        assert row[field].strip(), (
            row["sample_id"], field
        )

    assert row["review_status"] == "reviewed_static"

errors = Counter(r["classification"] for r in reviewed)
causes = Counter(r["root_cause"] for r in reviewed)

assert errors == {"FP": 19, "FN": 24}

print("=== RQ3 MANUAL REVIEW VALIDATION ===")
print("Original observations:", len(sample))
print("Reviewed observations:", len(reviewed))
print("Unique source cases:", len({
    r["case_id"] for r in reviewed
}))
print("False positives:", errors["FP"])
print("False negatives:", errors["FN"])

print("\nRoot cause distribution:")

for cause, count in causes.most_common():
    print(f"{cause}: {count}")

with output.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Root_Cause", "Count", "Percentage"
    ])

    for cause, count in causes.most_common():
        writer.writerow([
            cause,
            count,
            round(count / len(reviewed) * 100, 2)
        ])

print("\nSample consistency: PASSED")
print("Review completeness: PASSED")
print("Classification consistency: PASSED")
print("MANUAL REVIEW VALIDATION: PASSED")
print("Catalogue saved:", output)
