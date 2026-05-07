from __future__ import annotations


def create_hypothetical_document(query: str) -> str:
    """HyDE-style placeholder.

    Real HyDE uses an LLM to write a hypothetical answer document, then embeds
    that document for retrieval. This deterministic version documents the
    interface while staying runnable offline.
    """

    return (
        "This document discusses the likely answer, important definitions, "
        f"implementation details, and evidence related to: {query}"
    )

