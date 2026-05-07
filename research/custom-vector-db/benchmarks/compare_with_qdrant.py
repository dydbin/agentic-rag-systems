from __future__ import annotations

import argparse
import time

import numpy as np

from vector_store.collection import Point
from vector_store.numpy_index import NumpyIndex


def benchmark_custom(num_vectors: int, dim: int, top_k: int) -> float:
    rng = np.random.default_rng(42)
    vectors = rng.normal(size=(num_vectors, dim)).astype(np.float32)
    query = rng.normal(size=(dim,)).astype(np.float32)
    index = NumpyIndex(dim=dim, metric="cosine")
    index.upsert(
        [
            Point(id=str(i), vector=vectors[i].tolist(), payload={"group": i % 10})
            for i in range(num_vectors)
        ]
    )

    started = time.perf_counter()
    index.search(query.tolist(), top_k=top_k)
    return (time.perf_counter() - started) * 1000.0


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark custom vector search.")
    parser.add_argument("--num-vectors", type=int, default=10_000)
    parser.add_argument("--dim", type=int, default=384)
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    custom_ms = benchmark_custom(args.num_vectors, args.dim, args.top_k)
    print("engine,num_vectors,dim,top_k,latency_ms")
    print(f"custom_numpy,{args.num_vectors},{args.dim},{args.top_k},{custom_ms:.3f}")
    print("# Qdrant benchmark hook: add qdrant-client calls here when infra is running.")


if __name__ == "__main__":
    main()

