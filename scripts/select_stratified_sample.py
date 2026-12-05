import csv
import random
from pathlib import Path
from collections import defaultdict, Counter
from itertools import product

root = Path(__file__).resolve().parents[1]

source = root / "tables/rq3_all_errors.csv"

with source.open() as f:
    errors = list(csv.DictReader(f))

assert len(errors) == 529

with (root / "ground_truth/labels.csv").open() as f:
    labels = {
        r["case_id"]: r
        for r in csv.DictReader(f)
    }

groups = defaultdict(list)

for row in errors:

    mode = row["mode"]

    if mode == "baseline":
        mode = "default"

    key = (
        row["tool"],
        mode,
        row["classification"],
        row["language"]
    )

    groups[key].append(row)

rng = random.Random(42)

tools = [
    "Semgrep",
    "Opengrep",
    "SonarQube",
    "Joern"
]

modes = ["default", "tuned"]
error_types = ["FP", "FN"]
languages = ["Python", "JavaScript", "Java"]

sample = []
empty_groups = []

for key in product(
    tools, modes, error_types, languages
):

    candidates = groups.get(key, [])

    if not candidates:

        empty_groups.append(key)
        continue

    candidates = sorted(
        candidates,
        key=lambda r: r["case_id"]
    )

    selected = rng.choice(candidates)

    case_id = selected["case_id"]

    sample.append({
        "sample_id": f"M{len(sample)+1:03d}",
        **selected,
        "file_path": labels[case_id]["file_path"],
        "stratum_size": len(candidates),
        "review_status": "pending",
        "root_cause": "",
        "manual_explanation": "",
        "evidence": ""
    })

assert len(sample) + len(empty_groups) == 48

assert len({
    (r["tool"], r["mode"], r["case_id"])
    for r in sample
}) == len(sample)

for row in sample:

    path = root / "benchmark" / row["file_path"]

    assert path.is_file(), path

output = root / "tables/rq3_stratified_sample.csv"

with output.open("w", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(sample[0].keys())
    )

    writer.writeheader()
    writer.writerows(sample)

print("=== RQ3 STRATIFIED SAMPLE ===")

print("Random seed: 42")
print("Error population:", len(errors))
print("Expected strata: 48")
print("Non-empty strata:", len(sample))
print("Empty strata:", len(empty_groups))
print("Selected observations:", len(sample))

print("Unique source cases:", len({
    r["case_id"] for r in sample
}))

print("\nDistribution by tool:")

for key, value in Counter(
    r["tool"] for r in sample
).items():
    print(key, value)

print("\nDistribution by error type:")

for key, value in Counter(
    r["classification"] for r in sample
).items():
    print(key, value)

print("\nDistribution by language:")

for key, value in Counter(
    r["language"] for r in sample
).items():
    print(key, value)

print("\nEmpty strata:")

for key in empty_groups:
    print(" | ".join(key))

print("\nSource file validation: PASSED")
print("STRATIFIED SAMPLE SELECTION: PASSED")
print("Saved:", output)

