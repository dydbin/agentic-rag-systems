from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol


Metadata = dict[str, Any]


@dataclass(frozen=True)
class VectorPoint:
    id: str
    vector: list[float]
    payload: Metadata = field(default_factory=dict)


@dataclass(frozen=True)
class SearchResult:
    id: str
    score: float
    payload: Metadata = field(default_factory=dict)


class VectorStore(Protocol):
    def upsert(self, collection: str, points: list[VectorPoint]) -> None:
        """Insert or update points in a collection."""

    def search(
        self,
        collection: str,
        query_vector: list[float],
        top_k: int = 5,
        filters: Metadata | None = None,
    ) -> list[SearchResult]:
        """Return nearest vectors with optional metadata filtering."""

