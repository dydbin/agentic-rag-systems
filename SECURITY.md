# Security Policy

Agentic RAG Systems is intended for self-hosted experimentation and development. Treat all user documents, prompts, chat history, retrieval logs, and vector payloads as sensitive data.

## Supported Versions

The project is early-stage. Security fixes should target the default branch unless a release branch is introduced later.

## Reporting A Vulnerability

Please do not open a public issue for a vulnerability.

Use GitHub private vulnerability reporting if it is enabled for the repository. If it is not enabled yet, contact the maintainer through a private channel and include:

- affected component
- reproduction steps
- impact
- suggested fix, if known

## Public Repository Safety Rules

Never commit:

- `.env` or real secrets
- LLM API keys
- JWT secrets
- OAuth client secrets
- production database URLs
- private user documents
- database dumps
- Qdrant snapshots
- vector payloads from real users
- logs containing prompts, retrieved chunks, or personal data
- model checkpoints that cannot be redistributed

## Deployment Notes

Before deploying this project beyond local development:

- replace local default passwords
- configure JWT secrets through environment variables
- restrict FastAPI internal APIs behind Spring Boot or a private network
- enable HTTPS at the edge
- add rate limits
- add file upload scanning
- add tenant isolation tests
- review Qdrant payloads for sensitive text retention
- define data retention and deletion policies
