# Project Structure

이 문서는 현재 저장소 구조와 각 영역의 책임을 설명합니다.

```text
agentic-rag-systems/
  PROJECT.md
  README.md
  ROADMAP.md
  backend/
    springboot-api/
  ai-layer/
    fastapi-app/
  frontend/
    web/
  infra/
    docker-compose.yml
    mysql/
  docs/
  research/
    custom-vector-db/
    llm-finetuning/
    attention-optimization/
  scripts/
```

## Root

- `PROJECT.md`: 프로젝트 비전, 핵심 결정, 아키텍처 기준.
- `README.md`: 빠른 소개와 로컬 실행 안내.
- `ROADMAP.md`: 단계별 구현 계획.

## backend/springboot-api

Spring Boot 제품 백엔드입니다.

Responsibilities:

- authentication
- users
- expertise profiles
- document metadata
- document ownership
- chat sessions
- chat messages
- AI Layer client
- retrieval and citation logs
- feedback and harness metadata

## ai-layer/fastapi-app

FastAPI AI 실행 계층입니다.

Responsibilities:

- ingestion pipeline
- chunking
- embedding
- vector store access
- retrieval
- reranking
- generation
- MoE routing
- expert agents
- answer verification
- harness generation

## frontend/web

웹 UI workspace입니다.

Initial screens:

- login
- knowledge dashboard
- document upload
- chat
- citations panel
- harness workspace

## infra

로컬 개발 인프라입니다.

- `docker-compose.yml`: MySQL, Redis, Qdrant.
- `mysql/init.sql`: 초기 MySQL schema.

## docs

기획, 설계, 연구 정리 문서입니다.

Important docs:

- `architecture.md`
- `project-structure.md`
- `vector-db-design.md`
- `rag-papers.md`
- `experiments.md`

## research

제품 runtime과 분리된 학습, 실험, 벤치마크 영역입니다.

- `custom-vector-db`: vector search 내부 구조 학습과 Qdrant 비교.
- `llm-finetuning`: LoRA/QLoRA 실험.
- `attention-optimization`: attention 성능과 CUDA-aware 실험.

## scripts

개발 실행 보조 스크립트입니다.

- `run_infra.ps1`
- `run_ai_layer.ps1`
- `run_custom_vector_db.ps1`
