#!/usr/bin/env bash

shopt -s nullglob

for jar in */minecraft_server.*.jar; do
    dir=${jar%/*}
    echo "Processing $jar ..."

    (
        cd "$dir" || exit
        7z x "${jar##*/}" version.json
    )
done

printf "\n\n\nDone.\n"
