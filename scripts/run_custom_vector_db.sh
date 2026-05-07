#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../research/custom-vector-db"
export PYTHONPATH="$PWD"
python -m uvicorn vector_store.api:app --host 127.0.0.1 --port 8010
