import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]

with open(root / "ground_truth/labels.csv") as file:
    labels = list(csv.DictReader(file))

with open(root / "ground_truth/semantic_review.csv") as file:
    reviews = list(csv.DictReader(file))

templates = {
    "Django": "django_cases.py",
    "SQLAlchemy": "sqlalchemy_cases.py",
    "Sequelize": "sequelize_cases.py",
    "Knex.js": "knex_cases.py",
    "Hibernate": "hibernate_cases.py",
    "Spring JDBC": "spring_jdbc_cases.py"
}

expected = Counter(
    (templates[r["framework"]],
     r["pattern"],
     r["expected_label"])
    for r in labels
)

reviewed = Counter(
    (r["template"],
     r["pattern"],
     r["expected_label"])
    for r in reviews
)

assert len(labels) == 180
assert len(reviews) == 180
assert expected == reviewed, "Dataset mismatch"

assert all(count == 1 for count in expected.values())

mismatches = [
    r for r in reviews
    if r["expected_label"] != r["reviewed_label"]
]

assert all(r["rationale"].strip() for r in reviews)

print("=== SEMANTIC REVIEW VERIFICATION ===")
print("Ground truth cases:", len(labels))
print("Reviewed cases:", len(reviews))
print("Label mismatches:", len(mismatches))

print("\nReviewed labels:")
for label, count in Counter(
    r["reviewed_label"] for r in reviews
).items():
    print(f"  {label}: {count}")

print("\nReview status:")
for status, count in Counter(
    r["review_status"] for r in reviews
).items():
    print(f"  {status}: {count}")

if mismatches:
    raise SystemExit("VERIFICATION FAILED")

print("\nSEMANTIC REVIEW CONSISTENCY: PASSED")
