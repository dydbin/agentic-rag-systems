from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np

from vector_store.distance import normalize_rows


Metadata = dict[str, Any]


@dataclass(frozen=True)
class CollectionConfig:
    name: str
    dim: int
    metric: str = "cosine"


@dataclass(frozen=True)
class Point:
    id: str
    vector: list[float]
    payload: Metadata = field(default_factory=dict)


@dataclass(frozen=True)
class SearchHit:
    id: str
    score: float
    payload: Metadata = field(default_factory=dict)


def matches_filters(payload: Metadata, filters: Metadata | None) -> bool:
    if not filters:
        return True
    return all(payload.get(key) == value for key, value in filters.items())


class VectorCollection:
    """Small in-memory collection with numpy search.

    This is intentionally simple: one collection holds all vectors in a dense
    matrix for transparent brute-force nearest-neighbor search.
    """

    def __init__(self, config: CollectionConfig) -> None:
        self.config = config
        self._points: dict[str, Point] = {}

    def upsert(self, points: list[Point]) -> None:
        for point in points:
            if len(point.vector) != self.config.dim:
                raise ValueError(
                    f"point {point.id} has dim {len(point.vector)}, "
                    f"expected {self.config.dim}"
                )
            self._points[point.id] = point

    def get(self, point_id: str) -> Point | None:
        return self._points.get(point_id)

    def delete(self, point_id: str) -> bool:
        return self._points.pop(point_id, None) is not None

    def all_points(self) -> list[Point]:
        return list(self._points.values())

    def search(
        self,
        query_vector: list[float],
        top_k: int = 5,
        metric: str | None = None,
        filters: Metadata | None = None,
    ) -> list[SearchHit]:
        metric_name = metric or self.config.metric
        query = np.asarray(query_vector, dtype=np.float32)
        if query.shape[0] != self.config.dim:
            raise ValueError(
                f"query dim {query.shape[0]} does not match collection dim {self.config.dim}"
            )

        candidates = [
            point for point in self._points.values() if matches_filters(point.payload, filters)
        ]
        if not candidates:
            return []

        matrix = np.asarray([point.vector for point in candidates], dtype=np.float32)
        if metric_name == "cosine":
            normalized_matrix = normalize_rows(matrix)
            normalized_query = query / max(float(np.linalg.norm(query)), 1e-12)
            scores = normalized_matrix @ normalized_query
        elif metric_name == "dot":
            scores = matrix @ query
        else:
            raise ValueError(f"unsupported metric: {metric_name}")

        top_indices = np.argsort(scores)[::-1][:top_k]
        return [
            SearchHit(
                id=candidates[index].id,
                score=float(scores[index]),
                payload=candidates[index].payload,
            )
            for index in top_indices
        ]

