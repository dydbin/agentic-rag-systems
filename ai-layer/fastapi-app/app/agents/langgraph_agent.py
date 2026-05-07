from __future__ import annotations

import time
from typing import Any, TypedDict

from app.agents.crag_inspired import corrective_query, retrieval_confidence
from app.agents.self_rag_inspired import answer_is_supported, need_retrieval
from app.retrieval.agentic_retrieval import AgenticRetrievalPipeline


class AgentState(TypedDict, total=False):
    question: str
    rewritten_question: str
    answer: str
    citations: list[dict[str, Any]]
    confidence: str
    supported: bool
    latency_breakdown_ms: dict[str, float]
    workflow_trace: list[dict[str, Any]]


def _elapsed_ms(started: float) -> float:
    return round((time.perf_counter() - started) * 1000.0, 3)


def _prefix_breakdown(prefix: str, breakdown: dict[str, float]) -> dict[str, float]:
    return {f"{prefix}_{key}": value for key, value in breakdown.items()}


def run_agentic_rag(
    question: str,
    pipeline: AgenticRetrievalPipeline,
    top_k: int = 5,
) -> AgentState:
    """LangGraph-shaped workflow with a deterministic fallback.

    The core RAG logic remains in our own modules. LangGraph can later wrap this
    state transition function for durable execution and human-in-the-loop flows.
    """

    total_started = time.perf_counter()
    trace: list[dict[str, Any]] = []
    latency_breakdown: dict[str, float] = {}

    state: AgentState = {
        "question": question,
        "workflow_trace": trace,
        "latency_breakdown_ms": latency_breakdown,
    }

    stage_started = time.perf_counter()
    should_retrieve = need_retrieval(question)
    latency_breakdown["retrieval_decision_ms"] = _elapsed_ms(stage_started)
    trace.append({"step": "decide_retrieval", "need_retrieval": should_retrieve})

    if not should_retrieve:
        state.update({"answer": "No retrieval needed.", "citations": [], "supported": True})
        latency_breakdown["workflow_total_ms"] = _elapsed_ms(total_started)
        return state

    first = pipeline.answer(question, top_k=top_k)
    latency_breakdown.update(_prefix_breakdown("first_pass", first.latency_breakdown_ms))

    stage_started = time.perf_counter()
    confidence = retrieval_confidence(first.contexts)
    latency_breakdown["evaluate_context_ms"] = _elapsed_ms(stage_started)
    state["confidence"] = confidence
    trace.append(
        {
            "step": "retrieve",
            "pass": "first",
            "context_count": len(first.contexts),
            "confidence": confidence,
        }
    )

    if confidence == "low":
        stage_started = time.perf_counter()
        rewritten = corrective_query(question)
        latency_breakdown["rewrite_query_ms"] = _elapsed_ms(stage_started)
        trace.append({"step": "rewrite_query", "rewritten_question": rewritten})

        retry = pipeline.answer(rewritten, top_k=top_k)
        latency_breakdown.update(_prefix_breakdown("retry_pass", retry.latency_breakdown_ms))
        trace.append(
            {
                "step": "retrieve",
                "pass": "retry",
                "context_count": len(retry.contexts),
            }
        )
        state["rewritten_question"] = rewritten
        state["answer"] = retry.answer
        state["citations"] = retry.citations
    else:
        state["answer"] = first.answer
        state["citations"] = first.citations

    stage_started = time.perf_counter()
    state["supported"] = answer_is_supported(
        str(state.get("answer", "")),
        len(state.get("citations", [])),
    )
    latency_breakdown["validate_citation_ms"] = _elapsed_ms(stage_started)
    latency_breakdown["workflow_total_ms"] = _elapsed_ms(total_started)
    trace.append({"step": "validate_citation", "supported": state["supported"]})
    return state
