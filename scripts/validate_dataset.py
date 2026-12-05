import csv
import sys
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]
dataset = root / "pilot"
labels_file = dataset / "labels.csv"

errors = []
case_ids = set()
registered_files = set()

languages = Counter()
frameworks = Counter()
labels = Counter()

with labels_file.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

for row in rows:
    case_id = row["case_id"]
    label = row["expected_label"]
    file_path = dataset / row["file_path"]

    if case_id in case_ids:
        errors.append(f"Duplicate ID: {case_id}")

    case_ids.add(case_id)

    if not file_path.is_file():
        errors.append(f"Missing file: {file_path}")

    if file_path in registered_files:
        errors.append(f"Duplicate file: {file_path}")

    registered_files.add(file_path)

    if label not in ("safe", "unsafe"):
        errors.append(f"Invalid label: {case_id}")

    if file_path.stem != f"{case_id}_{label}":
        errors.append(f"Filename mismatch: {case_id}")

    languages[row["language"]] += 1
    frameworks[row["framework"]] += 1
    labels[label] += 1

source_files = {
    path
    for language in ("python", "javascript", "java")
    for path in (dataset / language).rglob("*")
    if path.is_file()
    and path.suffix in (".py", ".js", ".java")
}

for path in source_files - registered_files:
    errors.append(f"Unlabelled file: {path}")

if len(rows) != 12:
    errors.append("Expected 12 pilot cases")

if labels != {"safe": 6, "unsafe": 6}:
    errors.append("Incorrect label distribution")

if languages != {"Python": 4, "JavaScript": 4, "Java": 4}:
    errors.append("Incorrect language distribution")

print("=== PILOT DATASET VALIDATION ===")
print(f"Total cases: {len(rows)}")
print(f"Unique IDs: {len(case_ids)}")

print("\nLanguages:")
for name, count in languages.items():
    print(f"  {name}: {count}")

print("\nFrameworks:")
for name, count in frameworks.items():
    print(f"  {name}: {count}")

print("\nGround Truth:")
for name, count in labels.items():
    print(f"  {name}: {count}")

print(f"\nTotal errors: {len(errors)}")

if errors:
    for error in errors:
        print(error)
    print("VALIDATION FAILED")
    sys.exit(1)
else:
    print("VALIDATION PASSED")
