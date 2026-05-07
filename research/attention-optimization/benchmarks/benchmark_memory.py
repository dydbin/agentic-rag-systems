from __future__ import annotations

import argparse
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from attention.naive_attention import scaled_dot_product_attention


def main() -> None:
    parser = argparse.ArgumentParser(description="Measure CUDA memory for naive attention.")
    parser.add_argument("--seq-len", type=int, default=512)
    parser.add_argument("--heads", type=int, default=4)
    parser.add_argument("--head-dim", type=int, default=64)
    args = parser.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    q = torch.randn(1, args.heads, args.seq_len, args.head_dim, device=device)
    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats()
    context, weights = scaled_dot_product_attention(q, q, q)
    print(f"context.shape={tuple(context.shape)}")
    print(f"weights.shape={tuple(weights.shape)}")
    if device.type == "cuda":
        torch.cuda.synchronize()
        allocated = torch.cuda.max_memory_allocated() / (1024**2)
        reserved = torch.cuda.max_memory_reserved() / (1024**2)
        print(f"peak_allocated_mb={allocated:.2f}")
        print(f"peak_reserved_mb={reserved:.2f}")
    else:
        print("CUDA not available; memory stats are CUDA-only.")


if __name__ == "__main__":
    main()

