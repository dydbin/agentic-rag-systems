# Quickstart

This guide runs the local open-source development stack.

## Requirements

- Java 21
- Python 3.11+
- Docker Desktop or Docker Engine
- PowerShell on Windows, or Bash on Linux/macOS

## 1. Clone And Configure

Windows (PowerShell):
```powershell
git clone <repository-url>
cd agentic-rag-systems
Copy-Item .env.example .env
```

macOS/Linux (Bash/Zsh):
```bash
git clone <repository-url>
cd agentic-rag-systems
cp .env.example .env
```

## 2. Start Infrastructure

macOS/Linux only: Ensure scripts are executable:
```bash
chmod +x scripts/*.sh
```

Run the stack:

- Windows:`.\scripts\run_infra.ps1`
- macOS/Linux: `./scripts/run_infra.sh`

> **Note for Apple Silicon (M1/M2/M3):** If containers fail to start, use:
> `DOCKER_DEFAULT_PLATFORM=linux/amd64 ./scripts/run_infra.sh`

## 2.1 Verify Infrastructure (Smoke Test)

Ensure services are reachable before proceeding:

- Qdrant: `curl http://localhost:6333/collections` (Expect JSON with status "ok")
- Redis: `nc -zv localhost 6379` (Expect connection success)
- MySQL: Verify container status in Docker Desktop (Port 3306).

## 3. Start The AI Layer

```bash
cd ai-layer/fastapi-app
python -m venv .venv

# Activate environment:
# Windows: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

**Smoke test:**

- Windows: `Invoke-RestMethod http://127.0.0.1:8001/health`
- macOS/Linux: `curl http://127.0.0.1:8001/health`

## 4. Ingest A Demo Text

Windows (PowerShell):
```powershell
Invoke-RestMethod -Method Post [http://127.0.0.1:8001/ingest/text](http://127.0.0.1:8001/ingest/text) `
  -ContentType "application/json" `
  -Body '{"document_id":"demo","text":"Agentic-RAG searches evidence, evaluates context, verifies citations, and answers with grounded support."}'
```

macOS/Linux (Bash/Zsh):
```bash
curl -X POST [http://127.0.0.1:8001/ingest/text](http://127.0.0.1:8001/ingest/text) \
  -H "Content-Type: application/json" \
  -d '{"document_id":"demo","text":"Agentic-RAG searches evidence, evaluates context, verifies citations, and answers with grounded support."}'
```

## 5. Ask A Question

Windows (PowerShell):
```powershell
Invoke-RestMethod -Method Post [http://127.0.0.1:8001/rag/query](http://127.0.0.1:8001/rag/query) `
  -ContentType "application/json" `
  -Body '{"query":"What does Agentic-RAG verify?","top_k":3}'
```

macOS/Linux (Bash/Zsh):
```bash
curl -X POST [http://127.0.0.1:8001/rag/query](http://127.0.0.1:8001/rag/query) \
  -H "Content-Type: application/json" \
  -d '{"query":"What does Agentic-RAG verify?","top_k":3}'
```

---

## Notes

The Spring Boot backend is still in foundation work. Track implementation order in `TASKS.md`.