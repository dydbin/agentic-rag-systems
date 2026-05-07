from __future__ import annotations

from app.vectorstores.base import SearchResult


def _text_preview(text: str, limit: int = 240) -> str:
    return text if len(text) <= limit else f"{text[:limit].rstrip()}..."


def _citation_from_result(rank: int, result: SearchResult) -> dict[str, object]:
    text = str(result.payload.get("text", ""))
    return {
        "rank": rank,
        "point_id": result.id,
        "score": result.score,
        "document_id": result.payload.get("document_id"),
        "chunk_index": result.payload.get("chunk_index"),
        "source": result.payload.get("source") or result.payload.get("source_uri"),
        "title": result.payload.get("title"),
        "text_preview": _text_preview(text),
    }


def generate_grounded_answer(query: str, contexts: list[SearchResult]) -> dict[str, object]:
    """Return an extractive placeholder answer with citations.

    A real LLM call belongs behind this function later. The current behavior is
    intentionally boring and inspectable: it shows exactly which chunks were
    used and avoids pretending to know more than the retrieved context.
    """

    if not contexts:
        return {
            "answer": "I do not have enough retrieved context to answer yet.",
            "citations": [],
        }

    top = contexts[0]
    text = str(top.payload.get("text", ""))
    preview = text[:500]
    return {
        "answer": f"Based on the top retrieved chunk: {preview}",
        "citations": [
            _citation_from_result(rank, result)
            for rank, result in enumerate(contexts, start=1)
        ],
    }
