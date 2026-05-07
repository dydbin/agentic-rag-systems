# Personal MoE Agentic-RAG Project

이 문서는 프로젝트가 기억해야 할 기준점입니다. 구현 중 판단이 흔들릴 때는 이 문서를 우선합니다.

## One Line

사용자의 전문 자료를 개인 지식 베이스로 구조화하고, MoE 기반 전문 Agent들이 실시간 채팅에서 검색, 추론, 검증, harness engineering을 수행하는 개인 AI 검색 시스템.

## Product Goal

사용자는 자신의 전문성 있는 자료를 업로드하고 정리합니다. 시스템은 자료를 개인별 지식 저장소로 색인하고, 사용자는 로그인한 개인 AI와 실시간 채팅합니다. AI는 사용자의 자료를 근거로 높은 정확도의 답변을 만들고, 더 좋은 질문, 프롬프트, 평가 케이스, 검색 전략까지 스스로 개선하도록 돕습니다.

## Core Principles

- 개인 자료와 대화는 사용자 단위로 격리한다.
- 답변은 가능한 한 출처와 근거 chunk를 함께 제공한다.
- 한 번 검색하고 끝내지 않고, 정보 부족 여부를 판단해 재검색과 검증을 수행한다.
- MoE는 먼저 application-level expert routing으로 구현한다.
- Spring Boot는 제품 백엔드의 source of truth를 관리한다.
- FastAPI는 AI 실행과 실험 속도를 담당한다.
- MySQL은 서비스 데이터의 원천 저장소다.
- Qdrant는 재구축 가능한 vector index다.
- Harness Engineering은 부가 기능이 아니라 프로젝트의 차별화 포인트다.

## Technology Decisions

| Area | Decision |
|---|---|
| Backend | Java 21, Spring Boot 3 |
| Database | MySQL 8 |
| AI Layer | Python, FastAPI |
| Vector DB | Qdrant |
| Frontend | React or Next.js |
| Streaming | SSE first, WebSocket later if needed |
| Auth | Spring Security, JWT |
| Local Infra | Docker Compose |
| MoE Style | Application-level expert routing |

## System Boundary

```text
Frontend Web
  -> Spring Boot Backend
  -> MySQL
  -> FastAPI AI Layer
  -> Qdrant
  -> LLM / Embedding Provider
```

Spring Boot owns:

- user account and authentication
- user profile and expertise profile
- document metadata and ownership
- chat session and chat message persistence
- AI request authorization
- retrieval logs and citations
- answer feedback
- harness test metadata

FastAPI owns:

- document parsing
- chunking
- embedding
- Qdrant upsert and search
- query analysis
- MoE routing
- expert agent execution
- reranking
- answer generation
- answer verification
- harness generation

MySQL stores:

- users
- documents
- document chunks metadata
- chat sessions
- chat messages
- agent runs
- expert runs
- retrieval logs
- user feedback
- harness tests

Qdrant stores:

- chunk vectors
- document and chunk payload
- user_id payload for filtering
- document_id, chunk_id, title, page, section, tags, text preview

For the MVP, use one Qdrant collection with `user_id` payload filtering.

## MoE Experts

| Expert | Role |
|---|---|
| Research Expert | 개인 문서에서 핵심 근거를 찾아 설명한다. |
| Summary Expert | 긴 자료, 문서 묶음, 대화 맥락을 요약한다. |
| Compare Expert | 여러 문서, 관점, 기술, 전략을 비교한다. |
| Planning Expert | 자료 기반 실행 계획과 로드맵을 만든다. |
| Technical Expert | 코드, API, 아키텍처, 기술 문서를 분석한다. |
| Verifier Expert | 답변이 근거와 일치하는지 검증한다. |
| Harness Expert | 질문 템플릿, 평가 케이스, 프롬프트, 검색 전략을 개선한다. |

## Agentic-RAG Flow

```text
User Question
  -> Auth and context loading in Spring Boot
  -> FastAPI AI Layer
  -> Query Analyzer
  -> MoE Router
  -> Expert selection
  -> Retrieval plan
  -> Qdrant search
  -> Reranking
  -> Evidence sufficiency check
  -> Optional re-query
  -> Answer generation
  -> Verification
  -> Citations
  -> Streaming response
```

## Harness Engineering Scope

Harness Engineering means the system helps users make their personal AI more useful and measurable.

MVP harness features:

- 문서 기반 예상 질문 생성
- 좋은 질문 템플릿 생성
- 검색 품질 테스트 세트 생성
- 답변 평가 기준 생성
- 근거 누락과 hallucination 체크
- 사용자 전문 영역별 system prompt 개선안 생성

Later harness features:

- 반복 업무용 AI workflow 생성
- 문서별 coverage report
- retrieval regression test
- prompt versioning
- expert routing evaluation

## MVP Scope

Phase 1:

- Spring Boot health API
- FastAPI health API
- Docker Compose for MySQL, Redis, Qdrant
- MySQL schema for users, documents, chat, retrieval logs
- text ingest endpoint
- chunking
- deterministic embedding for local testing
- Qdrant upsert and search
- minimal Agentic-RAG workflow answer with citations

Phase 2:

- login and JWT
- user-scoped document metadata
- document upload handoff from Spring Boot to FastAPI
- chat session API
- SSE streaming from Spring Boot to frontend
- source-backed answer persistence

Phase 3:

- MoE Router
- Research, Summary, Verifier experts
- expert run logging
- answer confidence and citation validation
- basic harness generation

## Repository Shape

```text
backend/springboot-api       Main Spring Boot product backend
ai-layer/fastapi-app         FastAPI AI execution layer
frontend/web                 Web UI workspace
infra                        Local Docker infrastructure
docs                         Architecture, requirements, decisions
research                     Learning and research tracks
scripts                      Local run helpers
```

Research modules are kept under `research/` because they support learning and benchmarking, but they are not the product runtime path.
