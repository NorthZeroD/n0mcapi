#!/usr/bin/env bash

set -e

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

mkdir -p .temp
python -u src/download_async.py | tee .temp/download.log

for dir in versions/*; do
    [ -d "$dir" ] || continue

    version_id=$(basename "$dir")
    jar_file="$dir/${version_id}.jar"

    if [ -f "$jar_file" ]; then
        echo "Processing $jar_file ..."
        (
            cd "$dir"
            7z x "${version_id}.jar" version.json -y
        )
    else
        echo "Warning: $jar_file not found, skipping"
    fi
done

python -u src/generate_data_from_version_json.py | tee .temp/generate_data_from_version_json.log
python -u src/generate_data_from_version_json.py | tee .temp/generate_data_from_version_json.log
python -u src/generate_data_from_version_manifest_v2_json.py | tee .temp/generate_data_from_version_manifest_v2_json.log
