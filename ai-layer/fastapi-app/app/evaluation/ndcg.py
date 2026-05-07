from __future__ import annotations

import math


def ndcg_at_k(relevance: list[float], k: int) -> float:
    def dcg(values: list[float]) -> float:
        return sum(value / math.log2(index + 2) for index, value in enumerate(values))

    actual = dcg(relevance[:k])
    ideal = dcg(sorted(relevance, reverse=True)[:k])
    return 0.0 if ideal == 0 else actual / ideal

