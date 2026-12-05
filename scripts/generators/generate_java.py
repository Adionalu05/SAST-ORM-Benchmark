import csv
from pathlib import Path
from collections import Counter

from templates.hibernate_cases import HIBERNATE_CASES
from templates.spring_jdbc_cases import SPRING_JDBC_CASES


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

FRAMEWORKS = [
    ("Hibernate", "hibernate", HIBERNATE_CASES),
    ("Spring JDBC", "spring_jdbc", SPRING_JDBC_CASES)
]


def main():

    with LABELS.open(encoding="utf-8") as file:
        existing_rows = list(csv.DictReader(file))

    existing_rows = [
        row for row in existing_rows
        if row["language"] != "Java"
    ]

    assert len(existing_rows) == 120

    new_rows = []
    case_number = 121

    for framework, folder, cases in FRAMEWORKS:

        assert len(cases) == 30

        output_dir = BENCHMARK / "java" / folder
        output_dir.mkdir(parents=True, exist_ok=True)

        for pattern, label, code in cases:

            case_id = f"B{case_number:03d}"
            class_name = f"{case_id}_{label}"
            filename = f"{class_name}.java"

            source_code = code.replace(
                "CASE_CLASS", class_name
            )

            file_path = output_dir / filename

            file_path.write_text(
                source_code,
                encoding="utf-8"
            )

            new_rows.append({
                "case_id": case_id,
                "language": "Java",
                "framework": framework,
                "file_path": file_path.relative_to(
                    BENCHMARK
                ).as_posix(),
                "cwe": "CWE-89",
                "expected_label": label,
                "pattern": pattern
            })

            case_number += 1

    all_rows = existing_rows + new_rows

    assert len(new_rows) == 60
    assert len(all_rows) == 180
    assert len({
        row["case_id"] for row in all_rows
    }) == 180

    with LABELS.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=FIELDS
        )

        writer.writeheader()
        writer.writerows(all_rows)

    print("=== JAVA BENCHMARK GENERATION ===")
    print("Generated Java cases:", len(new_rows))

    print("Frameworks:", Counter(
        row["framework"] for row in new_rows
    ))

    print("Labels:", Counter(
        row["expected_label"] for row in new_rows
    ))

    print("Total benchmark cases:", len(all_rows))
    print("Ground truth updated successfully.")
    print("Generation completed successfully.")


if __name__ == "__main__":
    main()
