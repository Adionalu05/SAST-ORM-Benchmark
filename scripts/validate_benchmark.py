import csv
import ast
import subprocess
import hashlib

from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "benchmark"
LABELS = ROOT / "ground_truth" / "labels.csv"

errors = []
case_ids = set()
registered_files = set()
hashes = {}

languages = Counter()
frameworks = Counter()
labels = Counter()
distribution = Counter()
patterns = Counter()

with LABELS.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

for row in rows:

    case_id = row["case_id"]
    language = row["language"]
    framework = row["framework"]
    label = row["expected_label"]
    pattern = row["pattern"]

    path = DATASET / row["file_path"]

    if case_id in case_ids:
        errors.append(f"Duplicate ID: {case_id}")

    case_ids.add(case_id)

    if path in registered_files:
        errors.append(f"Duplicate path: {path}")

    registered_files.add(path)

    if label not in ("safe", "unsafe"):
        errors.append(f"Invalid label: {case_id}")

    if path.stem != f"{case_id}_{label}":
        errors.append(f"Filename mismatch: {case_id}")

    languages[language] += 1
    frameworks[framework] += 1
    labels[label] += 1
    distribution[(framework, label)] += 1
    patterns[(framework, pattern, label)] += 1

    if not path.is_file():
        errors.append(f"Missing file: {path}")
        continue

    code = path.read_text(encoding="utf-8")

    if not code.strip():
        errors.append(f"Empty file: {case_id}")

    digest = hashlib.sha256(
        code.encode("utf-8")
    ).hexdigest()

    if digest in hashes:
        errors.append(
            f"Identical source: {case_id} and {hashes[digest]}"
        )

    hashes[digest] = case_id

    if language == "Python":
        try:
            ast.parse(code)
        except SyntaxError as error:
            errors.append(f"{case_id}: {error}")

    elif language == "JavaScript":

        result = subprocess.run(
            ["node", "--check", str(path)],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            errors.append(f"{case_id}: {result.stderr}")

    elif language == "Java":

        class_file = (
            DATASET / "target" / "classes"
            / f"{path.stem}.class"
        )

        if not class_file.is_file():
            errors.append(
                f"Missing compiled class: {case_id}"
            )

        if "CASE_CLASS" in code:
            errors.append(
                f"Unresolved class placeholder: {case_id}"
            )

    else:
        errors.append(f"Unknown language: {language}")


source_files = {
    path
    for folder in ("python", "javascript", "java")
    for path in (DATASET / folder).rglob("*")
    if path.is_file()
    and path.suffix in (".py", ".js", ".java")
}

for path in source_files - registered_files:
    errors.append(f"Unlabelled file: {path}")


if len(rows) != 180:
    errors.append("Expected 180 benchmark cases")

if case_ids != {f"B{i:03d}" for i in range(1, 181)}:
    errors.append("Incorrect case ID sequence")

if labels != {"safe": 90, "unsafe": 90}:
    errors.append("Incorrect label distribution")

if languages != {
    "Python": 60,
    "JavaScript": 60,
    "Java": 60
}:
    errors.append("Incorrect language distribution")

expected_frameworks = [
    "Django",
    "SQLAlchemy",
    "Sequelize",
    "Knex.js",
    "Hibernate",
    "Spring JDBC"
]

for framework in expected_frameworks:

    if frameworks[framework] != 30:
        errors.append(
            f"Incorrect framework count: {framework}"
        )

    for label in ("safe", "unsafe"):

        if distribution[(framework, label)] != 15:
            errors.append(
                f"Incorrect distribution: {framework}, {label}"
            )

    framework_patterns = {
        pattern
        for fw, pattern, label in patterns
        if fw == framework
    }

    if len(framework_patterns) != 15:
        errors.append(
            f"Incorrect pattern count: {framework}"
        )

    for pattern in framework_patterns:
        for label in ("safe", "unsafe"):
            if patterns[(framework, pattern, label)] != 1:
                errors.append(
                    f"Invalid pair: {framework}, {pattern}, {label}"
                )


print("=== FULL BENCHMARK VALIDATION ===")

print("Total cases:", len(rows))
print("Unique IDs:", len(case_ids))
print("Registered files:", len(registered_files))
print("Unique source hashes:", len(hashes))

print("\nLanguages:")
for name, count in languages.items():
    print(f"  {name}: {count}")

print("\nFrameworks:")
for name, count in frameworks.items():
    print(f"  {name}: {count}")

print("\nGround Truth:")
for name, count in labels.items():
    print(f"  {name}: {count}")

print("\nFramework-label distribution:")
for (framework, label), count in distribution.items():
    print(f"  {framework} - {label}: {count}")

print("\nTotal errors:", len(errors))

if errors:
    for error in errors:
        print("ERROR:", error)

    print("VALIDATION FAILED")
    raise SystemExit(1)

print("VALIDATION PASSED")
