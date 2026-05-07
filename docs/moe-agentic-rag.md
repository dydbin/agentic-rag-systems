# MoE Agentic-RAG

## Purpose

MoE는 질문 유형에 맞는 전문 Agent를 선택하기 위한 routing layer입니다. 이 프로젝트에서는 모델 내부 MoE가 아니라 application-level MoE로 시작합니다.

## Router Inputs

- user question
- user expertise profile
- chat history summary
- available document metadata
- requested mode, if any

## Router Outputs

- selected experts
- retrieval strategy
- answer style
- verification requirements
- harness suggestions, if needed

Example:

```json
{
  "selected_experts": ["research", "planning", "verifier"],
  "retrieval_strategy": "hybrid",
  "needs_verification": true,
  "needs_harness": false
}
```

## Experts

| Expert | Trigger | Output |
|---|---|---|
| Research | 근거 검색, 개념 설명 | evidence notes and citations |
| Summary | 긴 문서 요약 | concise summary |
| Compare | 비교, 장단점, 선택지 | comparison table or decision notes |
| Planning | 실행 계획, 로드맵 | stepwise plan |
| Technical | 코드, API, 시스템 설계 | technical answer |
| Verifier | 근거 검증, citation 확인 | verification report |
| Harness | 질문, 평가, 프롬프트 개선 | test cases and prompt suggestions |

## Workflow

```text
analyze_query
  -> route_experts
  -> run_primary_experts
  -> merge_expert_outputs
  -> verify_answer
  -> return_answer_with_citations
```

## First Implementation

MVP router can be rule-based.

Later versions can use:

- LLM-based classifier
- embedding-based intent routing
- historical feedback signals
- expert performance scores
