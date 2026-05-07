# Self-Hosting Guide

This project is intended to be self-hostable, but it is currently early-stage. Start with local development before exposing any service to the internet.

## Local Topology

```text
Browser
  -> Spring Boot Backend
  -> FastAPI AI Layer
  -> MySQL / Redis / Qdrant
```

## Production-Like Topology

```text
HTTPS
  -> Reverse Proxy or API Gateway
  -> Spring Boot Backend
  -> Private FastAPI AI Layer
  -> Private MySQL
  -> Private Redis
  -> Private Qdrant
```

## Environment Variables

Use `.env.example` as a template, but do not reuse local defaults in production.

At minimum, configure:

- database credentials
- Redis endpoint
- Qdrant endpoint
- AI Layer base URL
- JWT secret
- LLM provider keys

## Storage

Plan separate storage for:

- original uploaded files
- parsed document text
- chunk metadata
- vector index
- chat history
- retrieval logs
- generated harness tests

## Backups

Back up MySQL first. Qdrant should be rebuildable from MySQL metadata and source documents, but snapshots can reduce recovery time.

## Multi-Tenant Isolation

Before hosting multiple users:

- enforce user ownership in Spring Boot
- filter Qdrant searches by `user_id`
- test cross-user document isolation
- avoid exposing raw vector payloads through public APIs

## Operational Warnings

This repository is not yet a production-ready SaaS starter. It is an open-source implementation path for a personal Agentic-RAG system. Treat deployment as an engineering project, not a one-command production install.
