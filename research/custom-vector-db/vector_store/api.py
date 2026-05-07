from __future__ import annotations

import os
import time
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from vector_store.collection import Point
from vector_store.storage import CollectionStorage


DATA_DIR = os.getenv("VECTOR_DB_DATA_DIR", "./data")


class CollectionCreateRequest(BaseModel):
    name: str
    dim: int
    metric: str = "cosine"


class CollectionCreateResponse(BaseModel):
    name: str
    dim: int
    metric: str


class PointInput(BaseModel):
    id: str
    vector: list[float]
    payload: dict[str, Any] = Field(default_factory=dict)


class UpsertRequest(BaseModel):
    points: list[PointInput]


class UpsertResponse(BaseModel):
    collection: str
    upserted: int


class SearchRequest(BaseModel):
    vector: list[float]
    top_k: int = 5
    metric: str | None = None
    filters: dict[str, Any] | None = None


class SearchResponse(BaseModel):
    collection: str
    hits: list[dict[str, Any]]
    latency_ms: float


app = FastAPI(title="Custom Mini Vector DB", version="0.1.0")
storage = CollectionStorage(DATA_DIR)
storage.load_all()


@app.get("/health")
def health() -> dict[str, object]:
    return {
        "status": "ok",
        "collections": sorted(storage.collections.keys()),
        "data_dir": DATA_DIR,
    }


@app.post("/collections", response_model=CollectionCreateResponse)
def create_collection(request: CollectionCreateRequest) -> CollectionCreateResponse:
    collection = storage.create_collection(
        name=request.name,
        dim=request.dim,
        metric=request.metric,
    )
    return CollectionCreateResponse(
        name=collection.config.name,
        dim=collection.config.dim,
        metric=collection.config.metric,
    )


@app.post("/collections/{name}/points", response_model=UpsertResponse)
def upsert_points(name: str, request: UpsertRequest) -> UpsertResponse:
    try:
        collection = storage.get_collection(name)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    collection.upsert(
        [
            Point(id=point.id, vector=point.vector, payload=point.payload)
            for point in request.points
        ]
    )
    storage.save_collection(name)
    return UpsertResponse(collection=name, upserted=len(request.points))


@app.post("/collections/{name}/search", response_model=SearchResponse)
def search_collection(name: str, request: SearchRequest) -> SearchResponse:
    try:
        collection = storage.get_collection(name)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    started = time.perf_counter()
    hits = collection.search(
        query_vector=request.vector,
        top_k=request.top_k,
        metric=request.metric,
        filters=request.filters,
    )
    latency_ms = (time.perf_counter() - started) * 1000.0
    return SearchResponse(
        collection=name,
        latency_ms=latency_ms,
        hits=[
            {"id": hit.id, "score": hit.score, "payload": hit.payload}
            for hit in hits
        ],
    )


@app.get("/collections/{name}/points/{point_id}")
def get_point(name: str, point_id: str) -> dict[str, Any]:
    try:
        collection = storage.get_collection(name)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    point = collection.get(point_id)
    if point is None:
        raise HTTPException(status_code=404, detail="point not found")
    return {"id": point.id, "vector": point.vector, "payload": point.payload}


@app.delete("/collections/{name}/points/{point_id}")
def delete_point(name: str, point_id: str) -> dict[str, object]:
    try:
        collection = storage.get_collection(name)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    deleted = collection.delete(point_id)
    storage.save_collection(name)
    return {"deleted": deleted}

