from __future__ import annotations

import time
from dataclasses import dataclass, field

from app.embeddings.embedder import HashEmbeddingModel
from app.generation.generator import generate_grounded_answer
from app.ingestion.chunker import chunk_text
from app.reranking.simple_reranker import rerank_by_token_overlap
from app.vectorstores.base import SearchResult, VectorPoint, VectorStore


@dataclass
class RAGAnswer:
    query: str
    answer: str
    citations: list[dict[str, object]]
    contexts: list[SearchResult]
    latency_breakdown_ms: dict[str, float] = field(default_factory=dict)


@dataclass
class IngestResult:
    document_id: str
    chunks_indexed: int
    latency_breakdown_ms: dict[str, float] = field(default_factory=dict)


def _elapsed_ms(started: float) -> float:
    return round((time.perf_counter() - started) * 1000.0, 3)


class AgenticRetrievalPipeline:
    """Retrieval and grounded generation step used inside Agentic-RAG."""

    def __init__(
        self,
        embedder: HashEmbeddingModel,
        vector_store: VectorStore,
        collection: str = "documents",
    ) -> None:
        self.embedder = embedder
        self.vector_store = vector_store
        self.collection = collection

    def ingest_document(
        self,
        document_id: str,
        text: str,
        metadata: dict[str, object] | None = None,
        chunk_size: int = 600,
        overlap: int = 80,
    ) -> int:
        result = self.ingest_document_with_metrics(
            document_id=document_id,
            text=text,
            metadata=metadata,
            chunk_size=chunk_size,
            overlap=overlap,
        )
        return result.chunks_indexed

    def ingest_document_with_metrics(
        self,
        document_id: str,
        text: str,
        metadata: dict[str, object] | None = None,
        chunk_size: int = 600,
        overlap: int = 80,
    ) -> IngestResult:
        total_started = time.perf_counter()

        stage_started = time.perf_counter()
        chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)
        chunking_ms = _elapsed_ms(stage_started)

        stage_started = time.perf_counter()
        vectors = self.embedder.embed_many(chunks)
        embedding_ms = _elapsed_ms(stage_started)

        points: list[VectorPoint] = []
        base_metadata = metadata or {}
        for index, (chunk, vector) in enumerate(zip(chunks, vectors, strict=True)):
            point_id = f"{document_id}:{index}"
            payload = {
                **base_metadata,
                "document_id": document_id,
                "chunk_index": index,
                "text": chunk,
            }
            points.append(
                VectorPoint(
                    id=point_id,
                    vector=vector,
                    payload=payload,
                )
            )

        stage_started = time.perf_counter()
        self.vector_store.upsert(self.collection, points)
        vector_upsert_ms = _elapsed_ms(stage_started)

        return IngestResult(
            document_id=document_id,
            chunks_indexed=len(points),
            latency_breakdown_ms={
                "chunking_ms": chunking_ms,
                "embedding_ms": embedding_ms,
                "vector_upsert_ms": vector_upsert_ms,
                "total_ms": _elapsed_ms(total_started),
            },
        )

    def answer(self, query: str, top_k: int = 5) -> RAGAnswer:
        total_started = time.perf_counter()

        stage_started = time.perf_counter()
        query_vector = self.embedder.embed(query)
        embedding_ms = _elapsed_ms(stage_started)

        stage_started = time.perf_counter()
        retrieved = self.vector_store.search(
            self.collection,
            query_vector=query_vector,
            top_k=top_k,
        )
        vector_search_ms = _elapsed_ms(stage_started)

        stage_started = time.perf_counter()
        contexts = rerank_by_token_overlap(query, retrieved)
        rerank_ms = _elapsed_ms(stage_started)

        stage_started = time.perf_counter()
        generated = generate_grounded_answer(query, contexts)
        generation_ms = _elapsed_ms(stage_started)

        return RAGAnswer(
            query=query,
            answer=str(generated["answer"]),
            citations=list(generated["citations"]),
            contexts=contexts,
            latency_breakdown_ms={
                "embedding_ms": embedding_ms,
                "vector_search_ms": vector_search_ms,
                "rerank_ms": rerank_ms,
                "generation_ms": generation_ms,
                "total_ms": _elapsed_ms(total_started),
            },
        )
