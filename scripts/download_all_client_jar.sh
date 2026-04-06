#!/usr/bin/env bash

mkdir -p .temp
source .venv/bin/activate
python -u src/download_async.py | tee .temp/download.log
