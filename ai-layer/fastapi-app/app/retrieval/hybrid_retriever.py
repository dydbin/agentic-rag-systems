from __future__ import annotations

import re

from app.vectorstores.base import SearchResult


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_가-힣]+")


def keyword_score(query: str, text: str) -> float:
    query_terms = set(TOKEN_PATTERN.findall(query.lower()))
    text_terms = set(TOKEN_PATTERN.findall(text.lower()))
    if not query_terms:
        return 0.0
    return len(query_terms & text_terms) / len(query_terms)


def blend_vector_and_keyword(query: str, results: list[SearchResult]) -> list[SearchResult]:
    blended: list[SearchResult] = []
    for result in results:
        text = str(result.payload.get("text", ""))
        score = (0.8 * result.score) + (0.2 * keyword_score(query, text))
        blended.append(SearchResult(id=result.id, score=score, payload=result.payload))
    blended.sort(key=lambda item: item.score, reverse=True)
    return blended

