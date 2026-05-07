# Configuration

Configuration should come from environment variables. Use `.env.example` as the local template.

## Spring Boot

| Variable | Default | Purpose |
|---|---|---|
| `SERVER_PORT` | `8080` | Spring Boot server port |
| `MYSQL_URL` | `jdbc:mysql://localhost:3306/agentic_rag` | JDBC URL |
| `MYSQL_USER` | `rag` | MySQL username |
| `MYSQL_PASSWORD` | `rag` | MySQL password |
| `REDIS_HOST` | `localhost` | Redis host |
| `REDIS_PORT` | `6379` | Redis port |
| `AI_LAYER_BASE_URL` | `http://localhost:8001` | FastAPI AI Layer URL |

## FastAPI AI Layer

| Variable | Default | Purpose |
|---|---|---|
| `AI_LAYER_APP_NAME` | `personal-moe-agentic-rag-ai-layer` | App name returned by health checks |
| `VECTOR_STORE` | `custom` | `custom` or `qdrant` |
| `EMBEDDING_DIM` | `128` | Local deterministic embedding size |
| `QDRANT_URL` | `http://localhost:6333` | Qdrant API URL |
| `LOG_LEVEL` | `INFO` | Python logging level |

## LLM Providers

Provider keys are intentionally not required for the earliest local tests.

When real LLM integration is added, set keys only through environment variables or a secret manager:

- `OPENAI_API_KEY`
- `ANTHROPIC_API_KEY`

Never commit provider keys.

## Docker Compose

`infra/docker-compose.yml` uses local defaults for development. Override them with `.env` when needed:

- `MYSQL_ROOT_PASSWORD`
- `MYSQL_DATABASE`
- `MYSQL_USER`
- `MYSQL_PASSWORD`

## Public Repo Rule

Commit `.env.example`, never `.env`.
