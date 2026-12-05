
import csv
import statistics
from pathlib import Path

base = Path("results/repetitions")
output = Path("results/statistics/runtime_statistics.csv")

output.parent.mkdir(parents=True, exist_ok=True)

rows = []

print("=== RUNTIME STATISTICAL ANALYSIS ===")

for tool in ("semgrep", "opengrep", "sonarqube", "joern"):

    modes = ("baseline", "tuned") if tool == "joern" else ("default", "tuned")

    for mode in modes:

        times = []

        for run in range(1, 4):

            path = base / tool / f"{mode}_run{run}_runtime_ns.txt"

            runtime = int(path.read_text().strip()) / 1e9

            assert runtime > 0

            times.append(runtime)

        mean = statistics.mean(times)
        std = statistics.stdev(times)
        variance = statistics.variance(times)
        cv = std / mean * 100

        rows.append({
            "Tool": tool,
            "Mode": mode,
            "Repetitions": len(times),
            "Run1_s": round(times[0], 4),
            "Run2_s": round(times[1], 4),
            "Run3_s": round(times[2], 4),
            "Mean_s": round(mean, 4),
            "Median_s": round(statistics.median(times), 4),
            "StdDev_s": round(std, 4),
            "Variance_s2": round(variance, 4),
            "Min_s": round(min(times), 4),
            "Max_s": round(max(times), 4),
            "CV_percent": round(cv, 4)
        })

        print(f"\n{tool.upper()} - {mode}")
        print(f"Runs: {len(times)}")
        print(f"Mean: {mean:.4f} seconds")
        print(f"Standard deviation: {std:.4f}")
        print(f"Variance: {variance:.4f}")
        print(f"CV: {cv:.2f}%")

assert len(rows) == 8
assert sum(row["Repetitions"] for row in rows) == 24

with output.open("w", newline="") as f:

    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

print("\nTotal configurations:", len(rows))
print("Total repetitions:", sum(r["Repetitions"] for r in rows))
print("RUNTIME VALIDATION: PASSED")
print("Saved:", output)
