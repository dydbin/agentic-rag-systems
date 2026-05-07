from __future__ import annotations


def citation_accuracy(required_ids: set[str], cited_ids: list[str]) -> float:
    if not cited_ids:
        return 0.0
    correct = sum(1 for cited_id in cited_ids if cited_id in required_ids)
    return correct / len(cited_ids)

