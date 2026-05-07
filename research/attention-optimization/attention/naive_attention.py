from __future__ import annotations

import argparse
import math

import torch


def scaled_dot_product_attention(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    mask: torch.Tensor | None = None,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Naive attention for learning.

    q, k, v shape: [batch, heads, sequence_length, head_dim]
    scores shape: [batch, heads, sequence_length, sequence_length]
    The score matrix is why attention memory grows quadratically with sequence length.
    """

    scores = q @ k.transpose(-2, -1) / math.sqrt(q.shape[-1])
    if mask is not None:
        scores = scores.masked_fill(mask == 0, float("-inf"))
    weights = torch.softmax(scores, dim=-1)
    context = weights @ v
    return context, weights


def main() -> None:
    parser = argparse.ArgumentParser(description="Run naive attention and print shapes.")
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--heads", type=int, default=4)
    parser.add_argument("--seq-len", type=int, default=8)
    parser.add_argument("--head-dim", type=int, default=16)
    args = parser.parse_args()

    q = torch.randn(args.batch_size, args.heads, args.seq_len, args.head_dim)
    k = torch.randn_like(q)
    v = torch.randn_like(q)
    context, weights = scaled_dot_product_attention(q, k, v)

    print(f"q.shape={tuple(q.shape)}")
    print(f"k.shape={tuple(k.shape)}")
    print(f"v.shape={tuple(v.shape)}")
    print(f"attention_weights.shape={tuple(weights.shape)}")
    print(f"context.shape={tuple(context.shape)}")


if __name__ == "__main__":
    main()

