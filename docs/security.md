# Security Notes

This project is designed as an open-source, self-hostable reference implementation. Security-sensitive deployment choices are left to the operator.

## Sensitive Data

Treat these as sensitive:

- uploaded documents
- parsed chunks
- vector payloads
- prompts
- chat messages
- retrieval logs
- citations
- user profiles
- generated harness tests

## Repository Hygiene

Do not commit:

- `.env`
- real API keys
- database dumps
- user documents
- Qdrant snapshots
- logs with prompts or retrieved chunks
- production hostnames or private IPs
- model checkpoints unless redistribution is allowed

## Runtime Boundaries

Recommended production boundary:

```text
Public Internet
  -> Frontend / API Gateway
  -> Spring Boot Backend
  -> Private network
  -> FastAPI AI Layer
  -> MySQL / Redis / Qdrant
```

FastAPI internal endpoints should not be directly public.

## Minimum Hardening Before Real Deployment

- Change all local default passwords.
- Use a secret manager or protected environment variables.
- Enable HTTPS.
- Protect Spring Boot APIs with authentication.
- Keep FastAPI behind Spring Boot or a private network.
- Add file type and file size limits.
- Add user ownership checks for documents and chats.
- Add Qdrant `user_id` filters and tests.
- Add data deletion flows.
- Add backups and restore tests.

## Prompt And Retrieval Safety

Agentic-RAG systems can accidentally expose retrieved context. Before using real private documents:

- restrict retrieval by authenticated user
- log only what is needed
- avoid storing full sensitive text in public logs
- review citation previews
- define retention policies
