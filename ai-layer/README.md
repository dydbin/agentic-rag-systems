# AI Layer

FastAPI 기반 AI 실행 영역입니다.

현재 구현 위치:

```text
ai-layer/fastapi-app
```

AI Layer responsibilities:

- document parsing
- chunking
- embedding
- Qdrant upsert/search
- retrieval
- reranking
- MoE routing
- expert agent execution
- answer generation
- answer verification
- harness generation

Spring Boot backend가 사용자 인증과 서비스 데이터 저장을 담당하고, 이 계층은 AI 실행 결과를 반환합니다.
