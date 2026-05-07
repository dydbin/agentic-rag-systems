# Research

제품 runtime과 분리된 연구, 학습, 벤치마크 영역입니다.

이 디렉터리는 MoE Agentic-RAG 제품을 직접 실행하기 위한 필수 경로가 아니라, 내부 원리 학습과 성능 비교를 위한 보조 트랙입니다.

## Modules

- `custom-vector-db`: vector search 내부 구조 학습과 Qdrant 비교.
- `llm-finetuning`: LoRA/QLoRA, adapter lifecycle 실험.
- `attention-optimization`: attention 구현과 latency/memory benchmark.

제품 MVP는 `backend/`, `ai-layer/`, `frontend/`, `infra/`를 중심으로 진행합니다.
