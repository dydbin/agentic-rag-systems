from __future__ import annotations

import uuid

from app.vectorstores.base import Metadata, SearchResult, VectorPoint


def _stable_qdrant_id(point_id: str) -> str:
    """Qdrant accepts integer or UUID point IDs.

    Our RAG layer uses human-readable IDs such as "doc:0", so we map them to a
    stable UUID and keep the original ID in the payload.
    """

    try:
        uuid.UUID(point_id)
        return point_id
    except ValueError:
        return str(uuid.uuid5(uuid.NAMESPACE_URL, point_id))


class QdrantVectorStore:
    """Qdrant-backed vector store.

    qdrant-client is optional at import time so beginners can still run the
    local toy path without starting infrastructure.
    """

    def __init__(self, url: str) -> None:
        try:
            from qdrant_client import QdrantClient
            from qdrant_client.http import models
        except ImportError as exc:
            raise RuntimeError(
                "qdrant-client is required for QdrantVectorStore. "
                "Install ai-layer requirements first."
            ) from exc

        self.client = QdrantClient(url=url)
        self.models = models

    def ensure_collection(self, collection: str, dim: int) -> None:
        collections = self.client.get_collections().collections
        if any(item.name == collection for item in collections):
            return
        self.client.create_collection(
            collection_name=collection,
            vectors_config=self.models.VectorParams(
                size=dim,
                distance=self.models.Distance.COSINE,
            ),
        )

    def upsert(self, collection: str, points: list[VectorPoint]) -> None:
        if not points:
            return
        self.ensure_collection(collection, len(points[0].vector))
        self.client.upsert(
            collection_name=collection,
            points=[
                self.models.PointStruct(
                    id=_stable_qdrant_id(point.id),
                    vector=point.vector,
                    payload={**point.payload, "_point_id": point.id},
                )
                for point in points
            ],
        )

    def search(
        self,
        collection: str,
        query_vector: list[float],
        top_k: int = 5,
        filters: Metadata | None = None,
    ) -> list[SearchResult]:
        query_filter = None
        if filters:
            query_filter = self.models.Filter(
                must=[
                    self.models.FieldCondition(
                        key=key,
                        match=self.models.MatchValue(value=value),
                    )
                    for key, value in filters.items()
                ]
            )
        hits = self.client.search(
            collection_name=collection,
            query_vector=query_vector,
            limit=top_k,
            query_filter=query_filter,
        )
        return [
            SearchResult(
                id=str((hit.payload or {}).get("_point_id", hit.id)),
                score=float(hit.score),
                payload=hit.payload or {},
            )
            for hit in hits
        ]
