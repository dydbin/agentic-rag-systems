from __future__ import annotations

from vector_store.collection import CollectionConfig, Point, SearchHit, VectorCollection


class NumpyIndex:
    """Thin wrapper around VectorCollection for benchmark naming clarity."""

    def __init__(self, dim: int, metric: str = "cosine") -> None:
        self.collection = VectorCollection(
            CollectionConfig(name="benchmark", dim=dim, metric=metric)
        )

    def upsert(self, points: list[Point]) -> None:
        self.collection.upsert(points)

    def search(
        self,
        query_vector: list[float],
        top_k: int = 5,
        filters: dict[str, object] | None = None,
    ) -> list[SearchHit]:
        return self.collection.search(query_vector, top_k=top_k, filters=filters)

