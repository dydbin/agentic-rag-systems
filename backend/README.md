# Backend

Spring Boot 기반 제품 백엔드 영역입니다.

현재 구현 위치:

```text
backend/springboot-api
```

Backend responsibilities:

- authentication and authorization
- users and expertise profiles
- document metadata and ownership
- chat sessions and messages
- AI Layer client
- retrieval logs and citations
- answer feedback
- harness test metadata

AI 실행 로직은 `../ai-layer/fastapi-app`에서 담당합니다.
