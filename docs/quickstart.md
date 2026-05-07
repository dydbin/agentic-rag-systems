# Quickstart

This guide runs the local open-source development stack.

## Requirements

- Java 21
- Python 3.11+
- Docker Desktop or Docker Engine
- PowerShell on Windows, or Bash on Linux/macOS

## 1. Clone And Configure

```powershell
git clone <repository-url>
cd agentic-rag-systems
Copy-Item .env.example .env
```

On Linux/macOS:

```bash
git clone <repository-url>
cd agentic-rag-systems
cp .env.example .env
```

## 2. Start Infrastructure

```powershell
.\scripts\run_infra.ps1
```

Or:

```bash
./scripts/run_infra.sh
```

This starts:

- MySQL
- Redis
- Qdrant

## 3. Start The AI Layer

```powershell
cd ai-layer\fastapi-app
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Smoke test:

```powershell
Invoke-RestMethod http://127.0.0.1:8001/health
```

## 4. Ingest A Demo Text

```powershell
Invoke-RestMethod -Method Post http://127.0.0.1:8001/ingest/text `
  -ContentType "application/json" `
  -Body '{"document_id":"demo","text":"Agentic-RAG searches evidence, evaluates context, verifies citations, and answers with grounded support."}'
```

## 5. Ask A Question

```powershell
Invoke-RestMethod -Method Post http://127.0.0.1:8001/rag/query `
  -ContentType "application/json" `
  -Body '{"query":"What does Agentic-RAG verify?","top_k":3}'
```

The response should include:

- `workflow: "agentic"`
- `workflow_trace`
- `citations`
- latency breakdown fields

## Notes

The Spring Boot backend is still in foundation work. Track implementation order in `TASKS.md`.
