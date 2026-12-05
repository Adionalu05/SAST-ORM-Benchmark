#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

OPENGREP="$HOME/.opengrep/cli/latest/opengrep"

mkdir -p results/repetitions/opengrep
mkdir -p results/repetitions/logs

sha256sum -c environment/frozen_dataset_sha256.txt
sha256sum -c environment/frozen_configs_sha256.txt
sha256sum -c environment/opengrep_sha256.txt

"$OPENGREP" --version

for mode in default tuned; do

    if [ "$mode" = "default" ]; then
        config="configs/default/opengrep-default.yaml"
    else
        config="configs/tuned/opengrep-custom.yaml"
    fi

    for run in 1 2 3; do

        echo "=== OPENGREP $mode RUN $run ==="

        start=$(date +%s%N)

        "$OPENGREP" scan \
            --config "$config" \
            --json \
            --output "results/repetitions/opengrep/${mode}_run${run}.json" \
            benchmark/python \
            benchmark/javascript \
            benchmark/java \
            2>&1 | tee "results/repetitions/logs/opengrep_${mode}_run${run}.log"

        end=$(date +%s%N)

        echo "$((end-start))" > \
            "results/repetitions/opengrep/${mode}_run${run}_runtime_ns.txt"

        echo "RUN $run COMPLETED"

    done

done

echo "OPENGREP REPETITIONS: COMPLETED"
