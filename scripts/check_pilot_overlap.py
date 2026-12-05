import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXTENSIONS = {".py", ".js", ".java"}
LANGUAGES = ("python", "javascript", "java")


def collect_files(dataset):
    files = {}

    for language in LANGUAGES:
        folder = ROOT / dataset / language

        for path in sorted(folder.rglob("*")):
            if path.is_file() and path.suffix in EXTENSIONS:
                content = path.read_bytes()
                digest = hashlib.sha256(content).hexdigest()

                files.setdefault(digest, []).append(
                    str(path.relative_to(ROOT))
                )

    return files


pilot = collect_files("pilot")
benchmark = collect_files("benchmark")

overlap = set(pilot) & set(benchmark)

print("=== PILOT-BENCHMARK OVERLAP CHECK ===")
print("Pilot files:", sum(map(len, pilot.values())))
print("Benchmark files:", sum(map(len, benchmark.values())))
print("Identical source hashes:", len(overlap))

if overlap:
    for digest in sorted(overlap):
        print("\nPilot:", pilot[digest])
        print("Benchmark:", benchmark[digest])

    print("\nEXACT OVERLAP DETECTED")
else:
    print("\nNo identical source files detected.")
    print("EXACT OVERLAP CHECK: PASSED")
