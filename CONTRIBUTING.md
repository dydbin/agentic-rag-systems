# Contributing

Thanks for helping improve Agentic RAG Systems.

## Project Direction

This project is an open-source, self-hostable reference implementation for a personal MoE Agentic-RAG system.

Before proposing a change, read:

- `PROJECT.md`
- `TASKS.md`
- `docs/architecture.md`
- `docs/api-contract.md`

## Development Principles

- Keep the product path Agentic-RAG first.
- Keep Spring Boot responsible for product data, identity, authorization, and API boundaries.
- Keep FastAPI responsible for AI execution, retrieval, MoE routing, verification, and harness generation.
- Do not commit secrets, private documents, database dumps, vector storage, model checkpoints, or user data.
- Prefer small pull requests with clear acceptance criteria.

## Local Setup

1. Copy `.env.example` to `.env`.
2. Start infrastructure with `scripts/run_infra.ps1` or `scripts/run_infra.sh`.
3. Start the AI Layer with `scripts/run_ai_layer.ps1` or `scripts/run_ai_layer.sh`.
4. Run FastAPI tests from `ai-layer/fastapi-app`:

```powershell
python -m pytest
```

## Pull Request Checklist

- The change matches `PROJECT.md`.
- The relevant task in `TASKS.md` is updated if needed.
- Tests or verification notes are included.
- No generated cache, local data, secrets, or private documents are included.
- Public docs are updated when behavior changes.

## Reporting Bugs

Please include:

- What you expected to happen.
- What actually happened.
- Steps to reproduce.
- Logs with secrets removed.
- OS and runtime versions when relevant.
