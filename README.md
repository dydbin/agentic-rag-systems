# Agentic RAG Systems

Open-source, self-hostable reference implementation for a personal MoE Agentic-RAG system.

The goal is to help users organize their own expert documents, chat with a personal AI over that knowledge base, and improve answer quality through Agentic-RAG, expert routing, citation verification, and harness engineering.

## Status

Early-stage implementation.

The repository currently contains:

- project architecture and task plan
- Spring Boot backend skeleton
- FastAPI AI Layer skeleton
- local MySQL, Redis, Qdrant infrastructure
- minimal Agentic-RAG workflow path
- MoE router and harness module placeholders
- research modules for vector search, LoRA, and attention experiments

Track execution order in [TASKS.md](TASKS.md).

## Core Stack

| Layer | Stack | Role |
|---|---|---|
| Frontend | React or Next.js | Login, document upload, real-time chat UI |
| Backend | Java 21, Spring Boot 3 | Auth, users, documents, chat, permissions, product API |
| Database | MySQL 8 | Source of truth for product data and metadata |
| AI Layer | Python, FastAPI | Agentic-RAG, MoE routing, retrieval, verification, harness generation |
| Vector DB | Qdrant | User document chunk vector search |
| Infra | Docker Compose | Local MySQL, Redis, Qdrant runtime |

## Architecture

```text
Frontend Web
  -> Spring Boot Backend
  -> MySQL
  -> FastAPI AI Layer
  -> Qdrant
  -> LLM / Embedding Provider
```

Spring Boot owns product data and authorization. FastAPI owns AI execution. MySQL is the source of truth. Qdrant is a rebuildable vector index.

## Quickstart

Read [docs/quickstart.md](docs/quickstart.md) for the full guide.

Short version:

```powershell
Copy-Item .env.example .env
.\scripts\run_infra.ps1
.\scripts\run_ai_layer.ps1
```

AI Layer smoke test:

```powershell
Invoke-RestMethod http://127.0.0.1:8001/health
```

Ask a local Agentic-RAG question:

```powershell
Invoke-RestMethod -Method Post http://127.0.0.1:8001/rag/query `
  -ContentType "application/json" `
  -Body '{"query":"What does Agentic-RAG verify?","top_k":3}'
```

## Repository Structure

```text
agentic-rag-systems/
  PROJECT.md
  TASKS.md
  ROADMAP.md
  backend/
    springboot-api/
  ai-layer/
    fastapi-app/
  frontend/
    web/
  infra/
  docs/
  research/
  scripts/
```

See [docs/project-structure.md](docs/project-structure.md).

## Important Docs

- [PROJECT.md](PROJECT.md): project memory and product principles
- [TASKS.md](TASKS.md): implementation tasks and first sprint
- [docs/architecture.md](docs/architecture.md): system architecture
- [docs/api-contract.md](docs/api-contract.md): API boundary draft
- [docs/moe-agentic-rag.md](docs/moe-agentic-rag.md): MoE and Agentic-RAG design
- [docs/harness-engineering.md](docs/harness-engineering.md): harness engineering scope
- [docs/configuration.md](docs/configuration.md): environment variables
- [docs/security.md](docs/security.md): security notes
- [docs/self-hosting.md](docs/self-hosting.md): self-hosting guidance
- [docs/open-source.md](docs/open-source.md): public repository model
- [docs/maintainer-guide.md](docs/maintainer-guide.md): open-source maintainer workflow

## Open Source Safety

This repo is designed to be public. Do not commit:

- `.env`
- API keys
- JWT secrets
- private user documents
- chat logs
- database dumps
- Qdrant snapshots
- model checkpoints without redistribution rights

Use `.env.example` for local configuration examples.

## License

Apache-2.0. See [LICENSE](LICENSE).

## Contributing

Contributions are welcome once the project stabilizes. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and pick a task from [TASKS.md](TASKS.md).
