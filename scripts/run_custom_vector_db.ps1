Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$service = Join-Path $root "research/custom-vector-db"
$env:PYTHONPATH = $service
Set-Location $service
python -m uvicorn vector_store.api:app --host 127.0.0.1 --port 8010
