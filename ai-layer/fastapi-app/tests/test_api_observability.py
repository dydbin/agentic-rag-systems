from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_returns_request_id_body_and_header() -> None:
    response = client.get("/health", headers={"X-Request-ID": "health-test-id"})

    assert response.status_code == 200
    assert response.headers["x-request-id"] == "health-test-id"
    assert response.json()["request_id"] == "health-test-id"


def test_ingest_and_query_return_latency_breakdown_and_citations() -> None:
    ingest_response = client.post(
        "/ingest/text",
        headers={"X-Request-ID": "ingest-test-id"},
        json={
            "document_id": "observability-doc",
            "text": (
                "Qdrant stores vectors and payloads for semantic retrieval. "
                "MySQL stores product records and retrieval logs."
            ),
            "metadata": {"title": "Observability Test", "source": "unit-test"},
            "chunk_size": 80,
            "overlap": 10,
        },
    )

    assert ingest_response.status_code == 200
    ingest_body = ingest_response.json()
    assert ingest_response.headers["x-request-id"] == "ingest-test-id"
    assert ingest_body["request_id"] == "ingest-test-id"
    assert ingest_body["chunks_indexed"] >= 1
    assert ingest_body["latency_breakdown_ms"]["total_ms"] >= 0
    assert "vector_upsert_ms" in ingest_body["latency_breakdown_ms"]

    query_response = client.post(
        "/rag/query",
        headers={"X-Request-ID": "query-test-id"},
        json={"query": "What stores vectors?", "top_k": 3},
    )

    assert query_response.status_code == 200
    query_body = query_response.json()
    assert query_response.headers["x-request-id"] == "query-test-id"
    assert query_body["request_id"] == "query-test-id"
    assert query_body["workflow"] == "agentic"
    assert query_body["workflow_trace"]
    assert query_body["latency_breakdown_ms"]["endpoint_total_ms"] >= 0
    assert "first_pass_vector_search_ms" in query_body["latency_breakdown_ms"]
    assert query_body["citations"]

    first_citation = query_body["citations"][0]
    assert first_citation["rank"] == 1
    assert first_citation["document_id"] == "observability-doc"
    assert first_citation["text_preview"]


def test_agentic_query_returns_workflow_trace() -> None:
    response = client.post(
        "/rag/query",
        headers={"X-Request-ID": "agentic-test-id"},
        json={"query": "What does MySQL store?", "top_k": 3},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["request_id"] == "agentic-test-id"
    assert body["workflow"] == "agentic"
    assert body["workflow_trace"]
    assert "workflow_total_ms" in body["latency_breakdown_ms"]
