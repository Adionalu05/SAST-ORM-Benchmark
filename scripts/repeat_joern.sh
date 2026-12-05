
#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

JOERN_IMAGE=$(cat environment/joern_image.txt)

mkdir -p results/repetitions/joern
mkdir -p results/repetitions/logs

sha256sum -c environment/frozen_dataset_sha256.txt
sha256sum -c environment/frozen_configs_sha256.txt

docker image inspect "$JOERN_IMAGE" > /dev/null

for mode in baseline tuned; do

    if [ "$mode" = "baseline" ]; then
        config="default"
    else
        config="tuned"
    fi

    for run in 1 2 3; do

        echo "=== JOERN $mode RUN $run ==="

        base="results/repetitions/joern/${mode}_run${run}"

        start=$(date +%s%N)

        for lang in python javascript java; do

            echo "=== LANGUAGE: $lang ==="

            test -s "workspace/benchmark-${lang}-cpg.bin"

            output="${base}_${lang}.txt"

            rm -f "$output"

            docker run --rm --pull=never \
                -v "$PWD:/workspace" \
                -w /tmp \
                "$JOERN_IMAGE" joern \
                --script "/workspace/configs/$config/joern/joern_${mode}.sc" \
                --param "cpgFile=/workspace/workspace/benchmark-${lang}-cpg.bin" \
                --param "language=$lang" \
                --param "output=/workspace/$output" \
                2>&1 | tee "results/repetitions/logs/joern_${mode}_run${run}_${lang}.log"

            test -f "$output"

            echo "$lang COMPLETED"

        done

        end=$(date +%s%N)

        echo "$((end-start))" > "${base}_runtime_ns.txt"

        echo "RUN $run COMPLETED"

    done

done

echo "JOERN REPETITIONS: COMPLETED"
