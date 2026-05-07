from __future__ import annotations

import numpy as np

from vector_store.collection import Point, SearchHit, matches_filters
from vector_store.distance import cosine_similarity, dot_product


class BruteForceIndex:
    """Reference implementation that scores every vector one by one."""

    def __init__(self, metric: str = "cosine") -> None:
        self.metric = metric
        self.points: dict[str, Point] = {}

    def upsert(self, points: list[Point]) -> None:
        for point in points:
            self.points[point.id] = point

    def search(
        self,
        query_vector: list[float],
        top_k: int = 5,
        filters: dict[str, object] | None = None,
    ) -> list[SearchHit]:
        query = np.asarray(query_vector, dtype=np.float32)
        hits: list[SearchHit] = []
        for point in self.points.values():
            if not matches_filters(point.payload, filters):
                continue
            vector = np.asarray(point.vector, dtype=np.float32)
            if self.metric == "cosine":
                score = cosine_similarity(vector, query)
            elif self.metric == "dot":
                score = dot_product(vector, query)
            else:
                raise ValueError(f"unsupported metric: {self.metric}")
            hits.append(SearchHit(id=point.id, score=score, payload=point.payload))
        hits.sort(key=lambda hit: hit.score, reverse=True)
        return hits[:top_k]

