import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]

source = root / "tables/rq3_stratified_sample.csv"
output = root / "docs/rq3_manual_review_packet.md"

with source.open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 43

with output.open("w") as f:

    f.write("# RQ3 - Manual Error Analysis\n\n")
    f.write("Selected observations: 43\n\n")

    for row in rows:

        path = root / "benchmark" / row["file_path"]

        assert path.is_file(), path

        f.write(f"## {row['sample_id']}\n\n")

        for field in [
            "tool",
            "mode",
            "case_id",
            "language",
            "framework",
            "pattern",
            "ground_truth",
            "prediction",
            "classification",
            "file_path"
        ]:
            f.write(f"- {field}: {row[field]}\n")

        language = row["language"].lower()

        f.write(f"\n```{language}\n")
        f.write(path.read_text())
        f.write("\n```\n\n")

        f.write("Review status: pending\n\n")
        f.write("Root cause: pending\n\n")
        f.write("Evidence: pending\n\n")
        f.write("---\n\n")

print("=== MANUAL REVIEW PACKET ===")
print("Selected observations:", len(rows))
print("Unique source cases:", len({
    r["case_id"] for r in rows
}))
print("Source file validation: PASSED")
print("Review packet generated successfully.")
print("Saved:", output)
