from __future__ import annotations

from collections import defaultdict

import numpy as np

from app.vectorstores.base import Metadata, SearchResult, VectorPoint


def _matches_filters(payload: Metadata, filters: Metadata | None) -> bool:
    if not filters:
        return True
    return all(payload.get(key) == value for key, value in filters.items())


class CustomVectorStore:
    """Small in-process vector store used by the AI worker.

    The separate custom-vector-db service implements persistence and a FastAPI
    interface. This class keeps local demos simple and dependency-light.
    """

    def __init__(self) -> None:
        self._collections: dict[str, dict[str, VectorPoint]] = defaultdict(dict)

    def upsert(self, collection: str, points: list[VectorPoint]) -> None:
        for point in points:
            self._collections[collection][point.id] = point

    def search(
        self,
        collection: str,
        query_vector: list[float],
        top_k: int = 5,
        filters: Metadata | None = None,
    ) -> list[SearchResult]:
        query = np.asarray(query_vector, dtype=np.float32)
        query_norm = float(np.linalg.norm(query))
        if query_norm == 0:
            return []

        results: list[SearchResult] = []
        for point in self._collections.get(collection, {}).values():
            if not _matches_filters(point.payload, filters):
                continue
            vector = np.asarray(point.vector, dtype=np.float32)
            denom = float(np.linalg.norm(vector) * query_norm)
            score = 0.0 if denom == 0 else float(np.dot(vector, query) / denom)
            results.append(SearchResult(id=point.id, score=score, payload=point.payload))

        results.sort(key=lambda item: item.score, reverse=True)
        return results[:top_k]

