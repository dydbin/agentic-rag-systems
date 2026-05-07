from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class ExpertName(StrEnum):
    RESEARCH = "research"
    SUMMARY = "summary"
    COMPARE = "compare"
    PLANNING = "planning"
    TECHNICAL = "technical"
    VERIFIER = "verifier"
    HARNESS = "harness"


@dataclass(frozen=True)
class ExpertRoute:
    selected_experts: list[ExpertName]
    retrieval_strategy: str
    needs_verification: bool = True
    needs_harness: bool = False


class RuleBasedMoERouter:
    """Small first-pass router before replacing with model-assisted routing."""

    def route(self, query: str) -> ExpertRoute:
        normalized = query.lower()
        experts: list[ExpertName] = [ExpertName.RESEARCH]

        if any(token in normalized for token in ("요약", "summary", "summarize")):
            experts.append(ExpertName.SUMMARY)
        if any(token in normalized for token in ("비교", "compare", "versus", "vs")):
            experts.append(ExpertName.COMPARE)
        if any(token in normalized for token in ("계획", "전략", "plan", "strategy", "roadmap")):
            experts.append(ExpertName.PLANNING)
        if any(token in normalized for token in ("코드", "api", "architecture", "설계")):
            experts.append(ExpertName.TECHNICAL)
        if any(token in normalized for token in ("평가", "테스트", "prompt", "프롬프트", "harness")):
            experts.append(ExpertName.HARNESS)

        experts.append(ExpertName.VERIFIER)
        deduped = list(dict.fromkeys(experts))
        return ExpertRoute(
            selected_experts=deduped,
            retrieval_strategy="hybrid",
            needs_verification=True,
            needs_harness=ExpertName.HARNESS in deduped,
        )
