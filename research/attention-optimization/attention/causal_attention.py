from __future__ import annotations

import torch

from attention.naive_attention import scaled_dot_product_attention


def causal_mask(seq_len: int, device: torch.device | str = "cpu") -> torch.Tensor:
    """Lower-triangular mask so each token sees only previous tokens."""

    mask = torch.tril(torch.ones(seq_len, seq_len, device=device))
    return mask.view(1, 1, seq_len, seq_len)


def causal_attention(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
) -> tuple[torch.Tensor, torch.Tensor]:
    mask = causal_mask(q.shape[-2], q.device)
    return scaled_dot_product_attention(q, k, v, mask=mask)


if __name__ == "__main__":
    q = torch.randn(1, 2, 6, 8)
    context, weights = causal_attention(q, q, q)
    print(f"context.shape={tuple(context.shape)}")
    print(f"weights.shape={tuple(weights.shape)}")

