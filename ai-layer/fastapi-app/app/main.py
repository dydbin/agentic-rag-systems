from __future__ import annotations

import logging
import time
import uuid
from typing import Any

from fastapi import FastAPI, Request
from pydantic import BaseModel, Field, model_validator

from app.agents.langgraph_agent import run_agentic_rag
from app.core.config import settings
from app.core.observability import (
    configure_json_logging,
    get_request_id,
    request_id_context,
)
from app.embeddings.embedder import HashEmbeddingModel
from app.retrieval.agentic_retrieval import AgenticRetrievalPipeline
from app.vectorstores.custom_store import CustomVectorStore
from app.vectorstores.qdrant_store import QdrantVectorStore


class IngestTextRequest(BaseModel):
    document_id: str = Field(min_length=1)
    text: str = Field(min_length=1)
    metadata: dict[str, Any] = Field(default_factory=dict)
    chunk_size: int = Field(default=600, ge=1, le=8000)
    overlap: int = Field(default=80, ge=0)

    @model_validator(mode="after")
    def validate_chunk_window(self) -> "IngestTextRequest":
        if self.overlap >= self.chunk_size:
            raise ValueError("overlap must be smaller than chunk_size")
        return self


class IngestTextResponse(BaseModel):
    request_id: str
    document_id: str
    chunks_indexed: int
    vector_store: str
    latency_breakdown_ms: dict[str, float]


class QueryRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=50)


class Citation(BaseModel):
    rank: int
    point_id: str
    score: float
    document_id: str | None = None
    chunk_index: int | None = None
    source: str | None = None
    title: str | None = None
    text_preview: str = ""


class QueryResponse(BaseModel):
    request_id: str
    query: str
    answer: str
    citations: list[Citation]
    device: str = "cpu"
    latency_ms: float
    latency_breakdown_ms: dict[str, float]
    workflow: str
    workflow_trace: list[dict[str, Any]] = Field(default_factory=list)


def create_vector_store() -> Any:
    if settings.vector_store.lower() == "qdrant":
        return QdrantVectorStore(settings.qdrant_url)
    return CustomVectorStore()


configure_json_logging(settings.log_level)
logger = logging.getLogger("app.main")

app = FastAPI(title="Personal MoE Agentic RAG AI Layer", version="0.1.0")
embedder = HashEmbeddingModel(dim=settings.embedding_dim)
vector_store = create_vector_store()
retrieval_pipeline = AgenticRetrievalPipeline(
    embedder=embedder,
    vector_store=vector_store,
)


@app.middleware("http")
async def request_observability_middleware(request: Request, call_next: Any) -> Any:
    request_id = request.headers.get("x-request-id") or str(uuid.uuid4())
    token = request_id_context.set(request_id)
    started = time.perf_counter()

    logger.info(
        "request.start",
        extra={
            "event": "request.start",
            "method": request.method,
            "path": request.url.path,
        },
    )

    try:
        response = await call_next(request)
    except Exception:
        logger.exception(
            "request.error",
            extra={
                "event": "request.error",
                "method": request.method,
                "path": request.url.path,
                "latency_ms": round((time.perf_counter() - started) * 1000.0, 3),
            },
        )
        request_id_context.reset(token)
        raise

    response.headers["X-Request-ID"] = request_id
    logger.info(
        "request.complete",
        extra={
            "event": "request.complete",
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "latency_ms": round((time.perf_counter() - started) * 1000.0, 3),
        },
    )
    request_id_context.reset(token)
    return response


@app.get("/health")
def health() -> dict[str, object]:
    return {
        "status": "ok",
        "app": settings.app_name,
        "vector_store": settings.vector_store,
        "embedding_dim": settings.embedding_dim,
        "request_id": get_request_id(),
    }


@app.post("/ingest/text", response_model=IngestTextResponse)
def ingest_text(request: IngestTextRequest) -> IngestTextResponse:
    result = retrieval_pipeline.ingest_document_with_metrics(
        document_id=request.document_id,
        text=request.text,
        metadata=request.metadata,
        chunk_size=request.chunk_size,
        overlap=request.overlap,
    )
    return IngestTextResponse(
        request_id=get_request_id(),
        document_id=request.document_id,
        chunks_indexed=result.chunks_indexed,
        vector_store=settings.vector_store,
        latency_breakdown_ms=result.latency_breakdown_ms,
    )


@app.post("/rag/query", response_model=QueryResponse)
def query_rag(request: QueryRequest) -> QueryResponse:
    started = time.perf_counter()
    state = run_agentic_rag(request.query, retrieval_pipeline, top_k=request.top_k)
    answer = str(state.get("answer", ""))
    citations = list(state.get("citations", []))
    latency_breakdown = dict(state.get("latency_breakdown_ms", {}))
    workflow_trace = list(state.get("workflow_trace", []))
    workflow = "agentic"

    latency_ms = (time.perf_counter() - started) * 1000.0
    latency_breakdown["endpoint_total_ms"] = round(latency_ms, 3)
    return QueryResponse(
        request_id=get_request_id(),
        query=request.query,
        answer=answer,
        citations=citations,
        latency_ms=latency_ms,
        latency_breakdown_ms=latency_breakdown,
        workflow=workflow,
        workflow_trace=workflow_trace,
    )
