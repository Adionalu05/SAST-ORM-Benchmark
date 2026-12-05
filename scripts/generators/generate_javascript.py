import csv
from pathlib import Path

from templates.sequelize_cases import SEQUELIZE_CASES
from templates.knex_cases import KNEX_CASES


ROOT = Path(__file__).resolve().parents[2]
BENCHMARK = ROOT / "benchmark"
LABELS_FILE = ROOT / "ground_truth" / "labels.csv"

FIELDS = [
    "case_id",
    "language",
    "framework",
    "file_path",
    "cwe",
    "expected_label",
    "pattern"
]


def create_case(number, framework, folder, label, pattern, code):

    case_id = f"B{number:03d}"
    filename = f"{case_id}_{label}.js"

    relative_path = Path("javascript") / folder / filename
    full_path = BENCHMARK / relative_path

    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(code, encoding="utf-8")

    return {
        "case_id": case_id,
        "language": "JavaScript",
        "framework": framework,
        "file_path": relative_path.as_posix(),
        "cwe": "CWE-89",
        "expected_label": label,
        "pattern": pattern
    }


def main():

    assert len(SEQUELIZE_CASES) == 30
    assert len(KNEX_CASES) == 30

    with LABELS_FILE.open(encoding="utf-8") as file:
        existing = list(csv.DictReader(file))

    existing = [
        row for row in existing
        if row["language"] != "JavaScript"
    ]

    python_rows = [
        row for row in existing
        if row["language"] == "Python"
    ]

    assert len(python_rows) == 60

    new_rows = []

    for number, (pattern, label, code) in enumerate(
        SEQUELIZE_CASES, start=61
    ):
        new_rows.append(
            create_case(
                number,
                "Sequelize",
                "sequelize",
                label,
                pattern,
                code
            )
        )

    for number, (pattern, label, code) in enumerate(
        KNEX_CASES, start=91
    ):
        new_rows.append(
            create_case(
                number,
                "Knex.js",
                "knex",
                label,
                pattern,
                code
            )
        )

    all_rows = existing + new_rows

    assert len({r["case_id"] for r in all_rows}) == len(all_rows)

    all_rows.sort(key=lambda row: row["case_id"])

    with LABELS_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(all_rows)

    print("Generated JavaScript cases:", len(new_rows))
    print("Total registered cases:", len(all_rows))


if __name__ == "__main__":
    main()
