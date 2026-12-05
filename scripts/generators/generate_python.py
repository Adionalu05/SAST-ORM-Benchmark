import csv
import ast
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[2]
BENCHMARK = ROOT / "benchmark"
LABELS = ROOT / "ground_truth" / "labels.csv"

FIELDS = [
    "case_id",
    "language",
    "framework",
    "file_path",
    "cwe",
    "expected_label",
    "pattern"
]

rows = []


def create_case(number, framework, label, pattern, code):
    case_id = f"B{number:03d}"

    folder = framework.lower()

    relative_path = Path(
        f"python/{folder}/{case_id}_{label}.py"
    )

    output = BENCHMARK / relative_path

    source = dedent(code).strip() + "\n"

    # Validate Python syntax before saving
    ast.parse(source)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(source, encoding="utf-8")

    rows.append({
        "case_id": case_id,
        "language": "Python",
        "framework": framework,
        "file_path": relative_path.as_posix(),
        "cwe": "CWE-89",
        "expected_label": label,
        "pattern": pattern
    })


def save_labels():
    LABELS.parent.mkdir(parents=True, exist_ok=True)

    existing = []

    if LABELS.exists() and LABELS.stat().st_size:
        with LABELS.open(encoding="utf-8") as file:
            existing = list(csv.DictReader(file))

    existing = [
        row for row in existing
        if row["language"] != "Python"
    ]

    combined = sorted(
        existing + rows,
        key=lambda row: row["case_id"]
    )

    with LABELS.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(combined)

    print(f"Generated Python cases: {len(rows)}")
    print(f"Total registered cases: {len(combined)}")

from templates.django_cases import DJANGO_CASES
from templates.sqlalchemy_cases import SQLALCHEMY_CASES


def main():
    assert len(DJANGO_CASES) == 30
    assert len(SQLALCHEMY_CASES) == 30

    for number, (pattern, label, code) in enumerate(
        DJANGO_CASES, start=1
    ):
        create_case(
            number,
            "Django",
            label,
            pattern,
            code
        )

    for number, (pattern, label, code) in enumerate(
        SQLALCHEMY_CASES, start=31
    ):
        create_case(
            number,
            "SQLAlchemy",
            label,
            pattern,
            code
        )

    save_labels()


if __name__ == "__main__":
    main()
