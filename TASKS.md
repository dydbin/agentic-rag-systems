# Project Tasks

이 문서는 Agentic-RAG 프로젝트를 실제 구현 task 단위로 나눈 실행 순서입니다.

기준 문서:

- `PROJECT.md`
- `ROADMAP.md`
- `docs/architecture.md`
- `docs/api-contract.md`

## Execution Rules

- 제품 경로는 처음부터 Agentic-RAG가 기본이다.
- 단순 검색 후 답변하는 흐름은 제품 MVP의 목표가 아니다.
- Spring Boot는 인증, 권한, 서비스 데이터, API 경계를 담당한다.
- FastAPI AI Layer는 Agentic workflow, MoE routing, 검색, 검증, harness 생성을 담당한다.
- MySQL은 source of truth다.
- Qdrant는 재구축 가능한 vector index다.
- 먼저 얇은 end-to-end path를 완성하고, 그 다음 기능을 넓힌다.

## Status Legend

| Status | Meaning |
|---|---|
| Done | 구현 또는 문서화 완료 |
| Todo | 아직 시작 전 |
| Doing | 진행 중 |
| Blocked | 외부 조건 때문에 막힘 |
| Verify | 구현은 있으나 실행 검증 필요 |

## Milestone 0: Project Alignment

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T0-01 | Done | 프로젝트 기준 문서 작성 | `PROJECT.md` | MoE Agentic-RAG 목표, 스택, 역할 경계가 정리되어 있다. |
| T0-02 | Done | 저장소 구조 정리 | `backend/`, `ai-layer/`, `frontend/`, `research/` | 제품 runtime과 연구 트랙이 분리되어 있다. |
| T0-03 | Done | Agentic-RAG 이름 정리 | `agentic_retrieval.py`, `AgenticRetrievalPipeline` | 제품 경로에 이전 RAG 명칭이 남아 있지 않다. |
| T0-04 | Done | 실행 스크립트 경로 정리 | `scripts/run_ai_layer.ps1`, `scripts/run_ai_layer.sh` | AI Layer 실행 경로가 `ai-layer/fastapi-app`를 바라본다. |
| T0-05 | Todo | Gradle wrapper 추가 | `backend/springboot-api/gradlew` | 로컬 Gradle 설치 없이 Spring Boot test/build 실행이 가능하다. |

## Milestone 1: Local Infrastructure

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T1-01 | Todo | Docker Compose 실행 검증 | MySQL, Redis, Qdrant containers | `scripts/run_infra.ps1` 실행 후 세 서비스가 healthy 상태다. |
| T1-02 | Todo | MySQL schema 검증 | `infra/mysql/init.sql` 적용 결과 | 모든 table이 생성되고 FK 오류가 없다. |
| T1-03 | Todo | Qdrant collection 전략 확정 | collection name, vector size, payload schema | MVP collection과 `user_id` filter 정책이 문서와 코드에 반영된다. |
| T1-04 | Todo | 환경 변수 정리 | `.env.example` | MySQL, Redis, Qdrant, AI Layer URL 설정 예시가 있다. |
| T1-05 | Todo | Health check 통합 점검 | infra smoke test commands | MySQL, Redis, Qdrant, Spring Boot, FastAPI health 확인 명령이 README에 있다. |

## Milestone 2: Spring Boot Product Backend Foundation

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T2-01 | Verify | Spring Boot health API 검증 | `GET /health` | Gradle wrapper로 test/build가 통과한다. |
| T2-02 | Todo | 공통 응답 포맷 정의 | response DTOs | 성공, 실패, validation error 응답 형식이 일정하다. |
| T2-03 | Todo | 전역 예외 처리 추가 | exception handler | validation, auth, not found, AI Layer error가 표준 응답으로 반환된다. |
| T2-04 | Todo | MySQL 연결 검증 | datasource config | local MySQL에 연결되고 schema validation이 통과한다. |
| T2-05 | Todo | JPA entity 1차 작성 | users, profiles, documents, chunks | 핵심 entity와 repository가 생성된다. |
| T2-06 | Todo | Chat entity 작성 | chat_sessions, chat_messages | 채팅 세션과 메시지를 저장할 수 있다. |
| T2-07 | Todo | Agent log entity 작성 | agent_runs, expert_runs, retrieval_logs, citations | Agentic workflow trace와 citation을 저장할 수 있다. |
| T2-08 | Todo | Harness entity 작성 | prompt_templates, harness_tests, cases, results | Harness metadata를 저장할 수 있다. |
| T2-09 | Todo | AI Layer client 골격 작성 | internal HTTP client | Spring Boot가 FastAPI health 또는 query endpoint를 호출할 수 있다. |

## Milestone 3: FastAPI Agentic-RAG Core

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T3-01 | Done | FastAPI health/test 검증 | existing tests | `python -m pytest`가 통과한다. |
| T3-02 | Verify | Agentic query endpoint 기본화 | `POST /rag/query` | 요청 시 항상 `workflow="agentic"`을 반환한다. |
| T3-03 | Todo | internal API contract 정리 | `/internal/ingest/text`, `/internal/chat` | Spring Boot에서 호출할 내부 API 모델이 고정된다. |
| T3-04 | Todo | 사용자 격리 필드 추가 | request models with `user_id` | ingest/search 요청이 `user_id`를 포함한다. |
| T3-05 | Todo | Qdrant payload filter 적용 | vector search filter | 사용자별 문서 chunk만 검색된다. |
| T3-06 | Todo | Agentic workflow 단계 명시화 | analyze, route, retrieve, evaluate, verify | workflow trace에 각 단계가 기록된다. |
| T3-07 | Todo | Evidence sufficiency check 개선 | confidence model | 근거 부족 시 query rewrite와 retry가 실행된다. |
| T3-08 | Todo | Citation validation 개선 | verifier result | 답변과 citation 수, 근거 일치 여부가 검증된다. |

## Milestone 4: Document Ingestion Vertical Slice

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T4-01 | Todo | 문서 등록 API | `POST /api/documents` | 로그인 사용자 기준 document metadata가 저장된다. |
| T4-02 | Todo | 텍스트 문서 처리 요청 | Spring Boot -> FastAPI | Spring Boot가 FastAPI ingest를 호출한다. |
| T4-03 | Todo | chunk metadata 저장 | `document_chunks` rows | Qdrant vector id와 MySQL chunk id가 연결된다. |
| T4-04 | Todo | 문서 상태 관리 | UPLOADED, PROCESSING, INDEXED, FAILED | 처리 성공/실패 상태가 document에 반영된다. |
| T4-05 | Todo | PDF/DOCX 파싱 준비 | parser abstraction | 텍스트 ingest 이후 파일 파서 확장이 가능한 구조다. |
| T4-06 | Todo | 문서 목록 API | `GET /api/documents` | 사용자별 문서 목록과 처리 상태를 조회할 수 있다. |

## Milestone 5: Agentic Chat Vertical Slice

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T5-01 | Todo | 채팅 세션 생성 API | `POST /api/chat/sessions` | 사용자별 chat session이 생성된다. |
| T5-02 | Todo | 사용자 메시지 저장 | `chat_messages` row | 질문이 MySQL에 저장된다. |
| T5-03 | Todo | Spring Boot -> FastAPI Agentic 호출 | AI Layer client method | 질문, user_id, session_id, top_k가 FastAPI에 전달된다. |
| T5-04 | Todo | AI 답변 저장 | assistant message row | 답변, latency, confidence가 저장된다. |
| T5-05 | Todo | Citation 저장 | `citations` rows | assistant message와 검색 근거가 연결된다. |
| T5-06 | Todo | Agent run 저장 | `agent_runs`, `expert_runs` | workflow trace와 selected experts가 저장된다. |
| T5-07 | Todo | 채팅 메시지 조회 API | `GET /api/chat/sessions/{id}/messages` | 대화와 citation을 함께 조회할 수 있다. |

## Milestone 6: Authentication And Personalization

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T6-01 | Todo | 회원가입 API | `POST /api/auth/signup` | email/password 기반 사용자를 생성한다. |
| T6-02 | Todo | 로그인 API | `POST /api/auth/login` | JWT access token을 반환한다. |
| T6-03 | Todo | Spring Security 적용 | protected APIs | 문서와 채팅 API는 인증 없이 접근할 수 없다. |
| T6-04 | Todo | 사용자 소유권 검증 | ownership checks | 다른 사용자의 문서와 채팅에 접근할 수 없다. |
| T6-05 | Todo | 전문성 프로필 API | `GET/PATCH /api/users/me/profile` | 개인 AI의 전문성 정보와 선호 언어를 저장한다. |
| T6-06 | Todo | Qdrant user filter end-to-end 검증 | integration test | 사용자 A 질문이 사용자 B 문서를 검색하지 않는다. |

## Milestone 7: MoE Expert System

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T7-01 | Verify | Rule-based MoE Router 골격 검증 | `app/moe/router.py` | 질문 유형별 expert list가 반환된다. |
| T7-02 | Todo | Query Analyzer 구현 | query intent result | 요약, 비교, 계획, 기술, harness 의도를 구분한다. |
| T7-03 | Todo | Research Expert 구현 | evidence notes | 문서 근거 중심의 답변 재료를 만든다. |
| T7-04 | Todo | Summary Expert 구현 | summary output | 긴 문서와 검색 결과를 요약한다. |
| T7-05 | Todo | Compare Expert 구현 | comparison output | 여러 문서나 선택지를 비교한다. |
| T7-06 | Todo | Planning Expert 구현 | plan output | 근거 기반 실행 계획을 만든다. |
| T7-07 | Todo | Technical Expert 구현 | technical answer | 기술 문서, 코드, API 질문에 대응한다. |
| T7-08 | Todo | Verifier Expert 구현 | verification report | unsupported claim과 citation 누락을 찾는다. |
| T7-09 | Todo | Expert output merger 구현 | final answer draft | 여러 expert 결과를 하나의 답변으로 합친다. |

## Milestone 8: Real-Time Streaming

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T8-01 | Todo | FastAPI streaming event format 정의 | event schema | step, token, citation, done, error 이벤트가 정의된다. |
| T8-02 | Todo | Spring Boot SSE endpoint | `GET /api/chat/sessions/{id}/stream` | frontend가 SSE로 답변을 받을 수 있다. |
| T8-03 | Todo | Agent step streaming | route/retrieve/verify events | 사용자가 Agent 진행 단계를 볼 수 있다. |
| T8-04 | Todo | 답변 token streaming | token events | 답변이 실시간으로 표시된다. |
| T8-05 | Todo | streaming 실패 처리 | error events and persistence | 실패 시 사용자 메시지와 실패 로그가 남는다. |

## Milestone 9: Harness Engineering MVP

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T9-01 | Verify | Harness generator 골격 검증 | `app/harness/generator.py` | 문서 제목 기반 기본 질문을 생성한다. |
| T9-02 | Todo | 문서 기반 예상 질문 생성 | harness test cases | document_id 기준 질문, citation hint, rubric이 생성된다. |
| T9-03 | Todo | 질문 템플릿 생성 | prompt templates | 사용자가 반복 사용할 질문 템플릿을 저장한다. |
| T9-04 | Todo | Citation coverage 평가 | coverage result | 답변의 주요 주장에 근거가 붙었는지 확인한다. |
| T9-05 | Todo | Unsupported claim 검사 | verifier output | 문서에 없는 주장을 표시한다. |
| T9-06 | Todo | Harness test 실행 | test result rows | test case 실행 결과와 score가 저장된다. |
| T9-07 | Todo | Prompt 개선안 생성 | improved prompt draft | 사용자 전문성 프로필 기반 prompt 개선안을 만든다. |

## Milestone 10: Frontend MVP

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T10-01 | Todo | 웹 앱 scaffold | `frontend/web` app | 로컬에서 frontend dev server가 실행된다. |
| T10-02 | Todo | 로그인 화면 | login UI | JWT 로그인 후 protected page로 이동한다. |
| T10-03 | Todo | 지식 대시보드 | dashboard UI | 문서 목록과 처리 상태가 보인다. |
| T10-04 | Todo | 문서 업로드 화면 | upload UI | 문서를 업로드하고 처리 상태를 확인한다. |
| T10-05 | Todo | 채팅 화면 | chat UI | 질문, 답변, 진행 상태를 볼 수 있다. |
| T10-06 | Todo | Citation panel | source panel | 답변 옆에서 근거 문서와 chunk를 확인한다. |
| T10-07 | Todo | Expert trace view | trace UI | MoE router와 expert 실행 흐름을 확인한다. |
| T10-08 | Todo | Harness workspace | harness UI | 생성된 질문/평가 케이스를 보고 실행한다. |

## Milestone 11: Evaluation And Hardening

| ID | Status | Task | Output | Acceptance Criteria |
|---|---|---|---|---|
| T11-01 | Todo | Retrieval metrics 추가 | recall@k, mrr, ndcg | 평가 함수와 테스트가 있다. |
| T11-02 | Todo | Citation accuracy 측정 | citation metric | citation이 실제 근거와 맞는지 측정한다. |
| T11-03 | Todo | Latency logging 표준화 | timing fields | Spring Boot와 FastAPI latency를 연결해 볼 수 있다. |
| T11-04 | Todo | 실패 케이스 저장 | feedback and run logs | 낮은 평가 답변을 추적할 수 있다. |
| T11-05 | Todo | Agent workflow regression tests | test fixtures | 변경 후 Agentic behavior가 깨지지 않는다. |
| T11-06 | Todo | Docker-based smoke test | local smoke script | infra부터 API까지 한 번에 점검한다. |

## Recommended First Sprint

첫 sprint는 아래 10개 task만 집중합니다.

| Order | Task |
|---|---|
| 1 | T0-05 Gradle wrapper 추가 |
| 2 | T1-01 Docker Compose 실행 검증 |
| 3 | T1-02 MySQL schema 검증 |
| 4 | T1-03 Qdrant collection 전략 확정 |
| 5 | T2-01 Spring Boot health API 검증 |
| 6 | T2-04 MySQL 연결 검증 |
| 7 | T2-09 AI Layer client 골격 작성 |
| 8 | T3-03 internal API contract 정리 |
| 9 | T3-04 사용자 격리 필드 추가 |
| 10 | T5-03 Spring Boot -> FastAPI Agentic 호출 |

이 sprint가 끝나면 Spring Boot에서 FastAPI Agentic-RAG를 호출하는 최소 관통 흐름이 생깁니다.
