from __future__ import annotations

from collections import defaultdict

from app.vectorstores.base import SearchResult


def reciprocal_rank_fusion(
    ranked_lists: list[list[SearchResult]],
    k: int = 60,
) -> list[SearchResult]:
    """Merge multiple retrieval result lists with Reciprocal Rank Fusion."""

    scores: dict[str, float] = defaultdict(float)
    payloads: dict[str, dict[str, object]] = {}
    for ranked in ranked_lists:
        for rank, result in enumerate(ranked, start=1):
            scores[result.id] += 1.0 / (k + rank)
            payloads[result.id] = result.payload

    fused = [
        SearchResult(id=point_id, score=score, payload=payloads[point_id])
        for point_id, score in scores.items()
    ]
    fused.sort(key=lambda item: item.score, reverse=True)
    return fused


def make_query_variations(query: str) -> list[str]:
    """Cheap placeholder for multi-query generation.

    Later this can call an LLM. For now it keeps the flow demonstrable without
    adding API keys or a large local model.
    """

    return [
        query,
        f"definition and background for {query}",
        f"implementation details and examples for {query}",
    ]

