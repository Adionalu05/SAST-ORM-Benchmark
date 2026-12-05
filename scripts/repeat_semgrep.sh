#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

IMAGE=$(cat environment/semgrep_image.txt)

mkdir -p results/repetitions/semgrep
mkdir -p results/repetitions/logs

sha256sum -c environment/frozen_dataset_sha256.txt
sha256sum -c environment/frozen_configs_sha256.txt

docker image inspect "$IMAGE" > /dev/null

for mode in default tuned; do

    if [ "$mode" = "default" ]; then
        config="configs/default/semgrep-default.yaml"
    else
        config="configs/tuned/semgrep-custom.yaml"
    fi

    for run in 1 2 3; do

        echo "=== SEMGREP $mode RUN $run ==="

        start=$(date +%s%N)

        docker run --rm --pull=never \
            -v "$PWD:/src" \
            -w /src \
            "$IMAGE" semgrep scan \
            --config "$config" \
            --metrics off \
            --disable-version-check \
            --json \
            --output "results/repetitions/semgrep/${mode}_run${run}.json" \
            benchmark/python \
            benchmark/javascript \
            benchmark/java \
            2>&1 | tee "results/repetitions/logs/semgrep_${mode}_run${run}.log"

        end=$(date +%s%N)

        echo "$((end-start))" > \
            "results/repetitions/semgrep/${mode}_run${run}_runtime_ns.txt"

        echo "RUN $run COMPLETED"

    done

done

echo "SEMGREP REPETITIONS: COMPLETED"
