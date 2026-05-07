# Harness Engineering

Harness Engineering is the workspace that helps users improve how their personal AI searches, answers, and evaluates itself.

## Goals

- 개인 자료에서 좋은 질문을 뽑는다.
- 답변 품질을 측정할 테스트 케이스를 만든다.
- 프롬프트와 검색 전략을 개선한다.
- citation coverage와 unsupported claims를 점검한다.

## MVP Features

### Question Templates

사용자의 자료와 전문 분야를 기반으로 반복 사용 가능한 질문 템플릿을 생성합니다.

Examples:

- "이 문서를 기반으로 실행 계획을 만들어줘."
- "두 자료의 주장을 비교하고 근거를 붙여줘."
- "이 답변에서 근거가 부족한 부분을 찾아줘."

### Test Case Generation

문서별로 예상 질문, 기대 답변, citation hint, 평가 기준을 생성합니다.

### Prompt Improvement

사용자가 자주 묻는 질문과 낮은 평가를 받은 답변을 분석해 system prompt 또는 task prompt 개선안을 제안합니다.

### Retrieval Evaluation

검색된 chunk가 질문에 충분히 관련 있는지 평가합니다.

Metrics:

- recall at k
- citation accuracy
- unsupported claim rate
- answer groundedness

## Data Model

Harness data is stored in MySQL:

- `harness_tests`
- `harness_test_cases`
- `harness_test_results`
- `prompt_templates`

AI generation logic lives in FastAPI.
