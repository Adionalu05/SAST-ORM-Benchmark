import csv
import re
from pathlib import Path
from difflib import SequenceMatcher

ROOT = Path(__file__).resolve().parents[1]

EXTENSIONS = {".py", ".js", ".java"}
LANGUAGES = ("python", "javascript", "java")
THRESHOLD = 0.80


def collect(dataset):
    files = []

    for language in LANGUAGES:
        folder = ROOT / dataset / language

        for path in sorted(folder.rglob("*")):
            if path.is_file() and path.suffix in EXTENSIONS:
                files.append(path)

    return files


def normalize(path):
    code = path.read_text(encoding="utf-8")
    code = re.sub(r"\b[BP]\d{3}_(safe|unsafe)\b", "CASE", code)
    code = re.sub(r"\s+", "", code)
    return code


pilot = collect("pilot")
benchmark = collect("benchmark")

findings = []
comparisons = 0

for p in pilot:
    for b in benchmark:
        if p.suffix != b.suffix:
            continue

        comparisons += 1

        score = SequenceMatcher(
            None,
            normalize(p),
            normalize(b),
            autojunk=False
        ).ratio()

        if score >= THRESHOLD:
            findings.append([
                str(p.relative_to(ROOT)),
                str(b.relative_to(ROOT)),
                round(score * 100, 2)
            ])

findings.sort(key=lambda row: row[2], reverse=True)

output = ROOT / "results/validation/structural_similarity.csv"

with output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "pilot_file",
        "benchmark_file",
        "similarity_percent"
    ])
    writer.writerows(findings)

print("=== STRUCTURAL SIMILARITY CHECK ===")
print("Pilot cases:", len(pilot))
print("Benchmark cases:", len(benchmark))
print("Total comparisons:", comparisons)
print("Similarity threshold:", THRESHOLD * 100, "%")
print("Flagged pairs:", len(findings))

for row in findings[:10]:
    print(*row, sep=" | ")

print("Results saved:", output)
