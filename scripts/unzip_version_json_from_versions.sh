#!/usr/bin/env bash

set -e

BASE_DIR="versions"

for dir in "$BASE_DIR"/*; do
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
