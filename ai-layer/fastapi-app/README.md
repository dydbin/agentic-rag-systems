# FastAPI AI Layer

This service runs the AI side of the Personal MoE Agentic-RAG system.

## Responsibilities

- parse and chunk user documents
- create embeddings
- upsert and search Qdrant
- run retrieval and reranking
- route queries to MoE experts
- generate grounded answers
- verify citations
- generate harness assets

## Current Local Run

```powershell
cd ai-layer\fastapi-app
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8001
```

## Planned Modules

```text
app/
  agents/
  embeddings/
  generation/
  harness/
  ingestion/
  moe/
  reranking/
  retrieval/
  vectorstores/
```
