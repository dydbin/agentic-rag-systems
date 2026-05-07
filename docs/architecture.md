# Architecture

## Target System

이 프로젝트는 Spring Boot 제품 백엔드와 FastAPI AI Layer를 분리한 개인 MoE Agentic-RAG 시스템입니다.

```text
Browser
  -> Frontend Web
  -> Spring Boot API
  -> MySQL
  -> FastAPI AI Layer
  -> Qdrant
  -> LLM / Embedding Provider
```

## Service Split

### Spring Boot Backend

Spring Boot는 제품 도메인을 소유합니다.

- authentication and authorization
- users and expertise profiles
- document metadata
- document chunk metadata
- chat sessions and messages
- AI request authorization
- retrieval logs
- citations
- user feedback
- harness tests

Spring Boot는 FastAPI를 직접 노출하지 않고, 사용자 권한과 서비스 정책을 확인한 뒤 AI Layer를 호출합니다.

### FastAPI AI Layer

FastAPI는 AI 실행 엔진입니다.

- parsing
- chunking
- embedding
- Qdrant upsert/search
- query analysis
- MoE routing
- expert agent execution
- reranking
- answer generation
- verification
- harness generation

FastAPI는 서비스 데이터의 최종 소유자가 아닙니다. 실행 결과와 검색 결과는 Spring Boot가 MySQL에 저장합니다.

## Data Ownership

MySQL is the source of truth.

Qdrant is a vector index. If Qdrant data is lost, it should be possible to rebuild the index from MySQL document and chunk metadata plus original document storage.

For MVP, use one Qdrant collection and filter by `user_id` in payload.

## Chat Flow

```text
User
  -> Frontend chat message
  -> Spring Boot validates JWT
  -> Spring Boot stores user message
  -> Spring Boot calls FastAPI /chat or /rag/query
  -> FastAPI runs MoE Agentic-RAG
  -> FastAPI streams answer events
  -> Spring Boot forwards SSE events
  -> Spring Boot stores assistant message, citations, expert runs
```

## Ingestion Flow

```text
User uploads document
  -> Spring Boot validates ownership
  -> Spring Boot stores document metadata
  -> Spring Boot sends processing request to FastAPI
  -> FastAPI parses document
  -> FastAPI chunks document
  -> FastAPI embeds chunks
  -> FastAPI upserts vectors to Qdrant
  -> Spring Boot stores chunk metadata and document status
```

## MoE Routing

The first implementation is application-level MoE.

```text
Query Analyzer
  -> MoE Router
  -> selected experts
  -> expert outputs
  -> Verifier Expert
  -> final answer
```

Initial experts:

- Research Expert
- Summary Expert
- Compare Expert
- Planning Expert
- Technical Expert
- Verifier Expert
- Harness Expert

## Agentic Loop

```text
START
  -> analyze_query
  -> route_experts
  -> plan_retrieval
  -> retrieve
  -> rerank
  -> evaluate_evidence
  -> generate_answer
  -> verify_answer
  -> END
```

If evidence is weak:

```text
evaluate_evidence
  -> rewrite_query
  -> retrieve_again
  -> rerank
  -> generate_answer
```

## Runtime Dependencies

Local development should start these services through Docker Compose:

- MySQL 8
- Redis 7
- Qdrant

Redis is optional for the earliest MVP, but it is reserved for job status, streaming session state, and cache.
