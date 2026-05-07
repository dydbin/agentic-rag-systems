from __future__ import annotations

import re

from app.vectorstores.base import SearchResult


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_가-힣]+")


def rerank_by_token_overlap(query: str, results: list[SearchResult]) -> list[SearchResult]:
    """Simple lexical reranker for transparent baseline behavior."""

    query_terms = set(TOKEN_PATTERN.findall(query.lower()))
    if not query_terms:
        return results

    def combined_score(result: SearchResult) -> float:
        text = str(result.payload.get("text", "")).lower()
        text_terms = set(TOKEN_PATTERN.findall(text))
        overlap = len(query_terms & text_terms) / max(len(query_terms), 1)
        return result.score + (0.15 * overlap)

    return sorted(results, key=combined_score, reverse=True)

