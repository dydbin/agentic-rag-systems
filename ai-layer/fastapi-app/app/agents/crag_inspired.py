from __future__ import annotations

from app.vectorstores.base import SearchResult


def retrieval_confidence(results: list[SearchResult]) -> str:
    """CRAG-inspired confidence bucket for corrective retrieval."""

    if not results:
        return "low"
    top_score = results[0].score
    if top_score >= 0.65:
        return "high"
    if top_score >= 0.35:
        return "medium"
    return "low"


def corrective_query(query: str) -> str:
    return f"{query} key facts definitions examples"

