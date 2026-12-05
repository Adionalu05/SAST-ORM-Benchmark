
#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

SONAR_URL="http://localhost:9000"
PROJECT="sast-orm-benchmark"
SONAR_SCANNER_IMAGE=$(cat environment/sonar_scanner_image.txt)

: "${SONAR_TOKEN:?SONAR_TOKEN is not set}"
export SONAR_TOKEN

mkdir -p results/repetitions/sonarqube
mkdir -p results/repetitions/logs

sha256sum -c environment/frozen_dataset_sha256.txt
sha256sum -c environment/frozen_configs_sha256.txt

curl -fsS "$SONAR_URL/api/system/status" |
    python -c 'import json,sys; assert json.load(sys.stdin)["status"] == "UP"'

curl -fsS \
    -H "Authorization: Bearer $SONAR_TOKEN" \
    "$SONAR_URL/api/authentication/validate" |
    python -c 'import json,sys; assert json.load(sys.stdin)["valid"]'

for mode in default tuned; do

    if [ "$mode" = "default" ]; then
        profile="Sonar way core"
    else
        profile="Sonar way comprehensive"
    fi

    for lang in py js java; do

        curl -fsS -X POST \
            -H "Authorization: Bearer $SONAR_TOKEN" \
            --data-urlencode "language=$lang" \
            --data-urlencode "qualityProfile=$profile" \
            --data-urlencode "project=$PROJECT" \
            "$SONAR_URL/api/qualityprofiles/add_project"

        echo "Profile activated: $lang - $profile"

    done

    for run in 1 2 3; do

        echo "=== SONARQUBE $mode RUN $run ==="

        base="results/repetitions/sonarqube/${mode}_run${run}"

        rm -f "${base}_report-task.txt"

        start=$(date +%s%N)

        docker run --rm --pull=never \
            --network host \
            -e SONAR_HOST_URL="$SONAR_URL" \
            -e SONAR_TOKEN \
            -v "$PWD/benchmark:/usr/src" \
            -v "$PWD/results/repetitions/sonarqube:/scan-output" \
            -w /usr/src \
            "$SONAR_SCANNER_IMAGE" \
            "-Dsonar.scanner.metadataFilePath=/scan-output/${mode}_run${run}_report-task.txt" \
            2>&1 | tee "results/repetitions/logs/sonarqube_${mode}_run${run}.log"

        test -s "${base}_report-task.txt"

        task=$(grep '^ceTaskId=' \
            "${base}_report-task.txt" | cut -d= -f2-)

        test -n "$task"

        status="PENDING"

        for attempt in $(seq 1 120); do

            status=$(curl -fsS \
                -H "Authorization: Bearer $SONAR_TOKEN" \
                "$SONAR_URL/api/ce/task?id=$task" |
                python -c 'import json,sys; print(json.load(sys.stdin)["task"]["status"])')

            case "$status" in
                SUCCESS)
                    break
                    ;;
                FAILED|CANCELED)
                    echo "SonarQube analysis failed: $status"
                    exit 1
                    ;;
            esac

            sleep 5

        done

        test "$status" = "SUCCESS"

        end=$(date +%s%N)

        echo "$((end-start))" > "${base}_runtime_ns.txt"

        curl -fsS \
            -H "Authorization: Bearer $SONAR_TOKEN" \
            "$SONAR_URL/api/issues/search?componentKeys=$PROJECT&resolved=false&ps=500&p=1" \
            -o "${base}_issues.json"

        curl -fsS \
            -H "Authorization: Bearer $SONAR_TOKEN" \
            "$SONAR_URL/api/hotspots/search?project=$PROJECT&ps=100&p=1" \
            -o "${base}_hotspots.json"

        python - "$base" <<'PY'
import json
import sys

base = sys.argv[1]

for category in ("issues", "hotspots"):

    with open(f"{base}_{category}.json") as f:
        data = json.load(f)

    count = len(data[category])
    total = data.get("paging", {}).get(
        "total", data.get("total")
    )

    assert count == total, "Incomplete export"

    print(f"{category}: {count}/{total}")

print("EXPORT VALIDATION: PASSED")
PY

        echo "RUN $run COMPLETED"

    done

done

echo "SONARQUBE REPETITIONS: COMPLETED"

