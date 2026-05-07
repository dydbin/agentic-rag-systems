# Agentic RAG Systems Roadmap

## Phase 1: Product Skeleton

- [ ] Spring Boot project boots locally from `backend/springboot-api`.
- [ ] FastAPI AI Layer boots locally from `ai-layer/fastapi-app`.
- [ ] Docker Compose starts MySQL, Redis, and Qdrant.
- [ ] MySQL schema covers users, documents, chunks, chat, agent runs, retrieval logs, feedback, and harness tests.
- [ ] Health APIs exist for Spring Boot and FastAPI.
- [ ] Local run scripts use the new repository structure.

## Phase 2: Personal Knowledge Base MVP

- [ ] JWT login.
- [ ] User profile and expertise profile.
- [ ] Document metadata API.
- [ ] Document upload API.
- [ ] Text ingest handoff from Spring Boot to FastAPI.
- [ ] Chunking pipeline.
- [ ] Embedding pipeline.
- [ ] Qdrant upsert/search with `user_id` filter.
- [ ] MySQL chunk metadata persistence.

## Phase 3: Real-Time RAG Chat

- [ ] Chat session API.
- [ ] Chat message persistence.
- [ ] SSE streaming from Spring Boot to frontend.
- [ ] Minimal Agentic-RAG answer with citations.
- [ ] Retrieval logs linked to chat messages.
- [ ] User feedback on answers.

## Phase 4: MoE Agentic-RAG

- [ ] Query Analyzer.
- [ ] MoE Router.
- [ ] Research Expert.
- [ ] Summary Expert.
- [ ] Compare Expert.
- [ ] Planning Expert.
- [ ] Technical Expert.
- [ ] Verifier Expert.
- [ ] Agent run and expert run logging.
- [ ] Evidence sufficiency check.
- [ ] Retry or re-query loop.

## Phase 5: Harness Engineering

- [ ] Document-based expected question generation.
- [ ] Question template generation.
- [ ] Prompt improvement suggestions.
- [ ] Retrieval quality test case generation.
- [ ] Citation coverage checks.
- [ ] Hallucination and unsupported-claim checks.
- [ ] Harness test result storage.

## Phase 6: Frontend Product Experience

- [ ] Login screen.
- [ ] Knowledge dashboard.
- [ ] Document upload and processing status.
- [ ] Real-time chat UI.
- [ ] Citation side panel.
- [ ] Expert routing trace view.
- [ ] Harness workspace.

## Phase 7: Research Tracks

- [ ] Compare Qdrant with `research/custom-vector-db`.
- [ ] RAG-Fusion and hybrid retrieval.
- [ ] HyDE retrieval.
- [ ] CRAG-inspired corrective retrieval.
- [ ] Self-RAG-inspired reflection.
- [ ] LoRA/QLoRA adapter lifecycle.
- [ ] Attention latency and memory benchmarks.
