from __future__ import annotations


def need_retrieval(question: str) -> bool:
    """Self-RAG-inspired retrieval decision heuristic."""

    simple_questions = {"hello", "hi", "thanks", "thank you"}
    return question.strip().lower() not in simple_questions


def answer_is_supported(answer: str, citation_count: int) -> bool:
    """Tiny answer critique baseline.

    Real Self-RAG would use learned reflection tokens or an evaluator model.
    This function keeps the decision point explicit and testable.
    """

    return citation_count > 0 and "not have enough" not in answer.lower()

