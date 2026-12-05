
import csv
import json
import re
from pathlib import Path
from itertools import combinations

base = Path("results/repetitions")
output = Path("results/statistics/detection_stability.csv")

with open("ground_truth/labels.csv") as f:
    labels = list(csv.DictReader(f))

expected = {r["file_path"] for r in labels}

assert len(labels) == len(expected) == 180

with open("results/processed/all_tools_evaluation.csv") as f:
    original = list(csv.DictReader(f))


def normalize(path):
    path = path.replace("\\", "/")

    if "benchmark/" in path:
        path = path.split("benchmark/", 1)[1]

    return path.removeprefix("./")


def get_findings(tool, mode, run):

    folder = base / tool
    prefix = f"{mode}_run{run}"
    detected = set()

    if tool in ("semgrep", "opengrep"):

        data = json.loads(
            (folder / f"{prefix}.json").read_text()
        )

        for finding in data["results"]:

            metadata = finding["extra"].get("metadata", {})
            cwe = str(metadata.get("cwe", ""))

            if re.search(r"\bCWE-89\b", cwe):
                detected.add(normalize(finding["path"]))

    elif tool == "sonarqube":

        for category in ("issues", "hotspots"):

            data = json.loads(
                (folder / f"{prefix}_{category}.json").read_text()
            )

            findings = data[category]

            total = data.get("paging", {}).get(
                "total", data.get("total")
            )

            assert len(findings) == total

            for finding in findings:

                rule = finding.get(
                    "rule", finding.get("ruleKey", "")
                )

                rule_id = rule.split(":")[-1]

                if rule_id in {"S2077", "S3649"}:

                    path = finding["component"].split(":", 1)[-1]

                    detected.add(normalize(path))

    elif tool == "joern":

        for lang in ("python", "javascript", "java"):

            path = folder / f"{prefix}_{lang}.txt"

            for line in path.read_text().splitlines():

                line = line.strip()

                if line:
                    detected.add(f"{lang}/{line}")

    unknown = detected - expected

    if unknown:
        raise ValueError(f"Unexpected paths: {unknown}")

    return detected


rows = []

print("=== DETECTION STABILITY ANALYSIS ===")

for tool in ("semgrep", "opengrep", "sonarqube", "joern"):

    modes = (
        ("baseline", "tuned")
        if tool == "joern"
        else ("default", "tuned")
    )

    for mode in modes:

        runs = [
            get_findings(tool, mode, run)
            for run in (1, 2, 3)
        ]

        stable = runs[0] == runs[1] == runs[2]

        agreements = []
        jaccards = []

        for a, b in combinations(runs, 2):

            agreement = (
                1 - len(a ^ b) / len(expected)
            ) * 100

            union = a | b

            jaccard = (
                len(a & b) / len(union)
                if union else 1.0
            )

            agreements.append(agreement)
            jaccards.append(jaccard)

        original_rows = [
            r for r in original
            if r["tool"].lower() == tool
            and r["mode"].lower() == mode
        ]

        assert len(original_rows) == 180

        original_ids = {
            r["case_id"]
            for r in original_rows
            if r["prediction"] == "unsafe"
        }

        original_detected = {
            r["file_path"]
            for r in labels
            if r["case_id"] in original_ids
        }

        original_match = all(
            run == original_detected for run in runs
        )

        variable_cases = len(
            set.union(*runs) - set.intersection(*runs)
        )

        rows.append({
            "Tool": tool,
            "Mode": mode,
            "Cases": len(expected),
            "Repetitions": 3,
            "Run1_Detected": len(runs[0]),
            "Run2_Detected": len(runs[1]),
            "Run3_Detected": len(runs[2]),
            "Variable_Cases": variable_cases,
            "Mean_Agreement_Percent": round(
                sum(agreements) / len(agreements), 4
            ),
            "Mean_Jaccard": round(
                sum(jaccards) / len(jaccards), 4
            ),
            "Identical_Predictions": stable,
            "Original_Result_Match": original_match
        })

        print(f"\n{tool.upper()} - {mode}")
        print("Detected:", [len(r) for r in runs])
        print("Variable cases:", variable_cases)
        print("Identical predictions:", stable)
        print("Original result match:", original_match)
        print(
            f"Mean agreement: "
            f"{sum(agreements)/len(agreements):.2f}%"
        )

assert len(rows) == 8

with output.open("w", newline="") as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

print("\nTotal configurations:", len(rows))
print("Total repetitions:", len(rows) * 3)
print("Total predictions:", len(rows) * 3 * 180)

all_stable = all(
    r["Identical_Predictions"] for r in rows
)

all_match = all(
    r["Original_Result_Match"] for r in rows
)

print("All configurations stable:", all_stable)
print("All original results matched:", all_match)

if all_stable and all_match:
    print("DETECTION STABILITY: PASSED")
else:
    print("DETECTION STABILITY: DIFFERENCES FOUND")

print("Saved:", output)
