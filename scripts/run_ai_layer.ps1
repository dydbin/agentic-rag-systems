Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$worker = Join-Path $root "ai-layer/fastapi-app"
$env:PYTHONPATH = $worker
Set-Location $worker
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
