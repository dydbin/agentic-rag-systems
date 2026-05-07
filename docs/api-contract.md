# API Contract Draft

이 문서는 Spring Boot와 FastAPI 사이의 초기 API 경계를 정리합니다. 실제 OpenAPI spec은 구현이 시작되면 별도 관리합니다.

## Frontend -> Spring Boot

### Auth

- `POST /api/auth/signup`
- `POST /api/auth/login`
- `GET /api/users/me`
- `PATCH /api/users/me/profile`

### Documents

- `POST /api/documents`
- `GET /api/documents`
- `GET /api/documents/{documentId}`
- `POST /api/documents/{documentId}/process`

### Chat

- `POST /api/chat/sessions`
- `GET /api/chat/sessions`
- `GET /api/chat/sessions/{sessionId}/messages`
- `POST /api/chat/sessions/{sessionId}/messages`
- `GET /api/chat/sessions/{sessionId}/stream`

### Harness

- `POST /api/harness/tests`
- `GET /api/harness/tests`
- `POST /api/harness/tests/{testId}/run`

## Spring Boot -> FastAPI

### Ingestion

`POST /internal/ingest/text`

```json
{
  "user_id": 1,
  "document_id": 10,
  "text": "document body",
  "metadata": {
    "title": "example",
    "source_type": "pdf"
  }
}
```

### Chat

`POST /internal/chat`

```json
{
  "user_id": 1,
  "session_id": 5,
  "message_id": 20,
  "query": "uploaded material 기반으로 전략을 세워줘",
  "top_k": 8,
  "stream": true
}
```

### Expected AI Response

```json
{
  "answer": "answer text",
  "selected_experts": ["research", "planning", "verifier"],
  "citations": [
    {
      "document_id": 10,
      "chunk_id": 100,
      "rank": 1,
      "score": 0.91
    }
  ],
  "confidence": 0.84,
  "latency_ms": 1280
}
```

### Harness

`POST /internal/harness/generate`

```json
{
  "user_id": 1,
  "document_id": 10,
  "mode": "test_cases"
}
```
