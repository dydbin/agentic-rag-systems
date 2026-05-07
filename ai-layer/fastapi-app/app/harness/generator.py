from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HarnessQuestion:
    question: str
    expected_citation_hint: str
    evaluation_rubric: str


class BasicHarnessGenerator:
    """Deterministic placeholder for document-based harness assets."""

    def generate_questions(self, title: str) -> list[HarnessQuestion]:
        return [
            HarnessQuestion(
                question=f"{title}의 핵심 주장을 근거와 함께 요약해줘.",
                expected_citation_hint="문서의 핵심 주장 chunk를 citation으로 포함해야 한다.",
                evaluation_rubric="답변이 문서 근거에 기반하고 핵심 주장을 빠뜨리지 않는지 확인한다.",
            ),
            HarnessQuestion(
                question=f"{title}를 기반으로 실행 계획을 만들어줘.",
                expected_citation_hint="계획의 주요 단계가 문서 내용과 연결되어야 한다.",
                evaluation_rubric="실행 단계가 구체적이고 문서에 없는 내용을 과도하게 추가하지 않는지 확인한다.",
            ),
        ]
