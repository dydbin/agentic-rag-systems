from __future__ import annotations

import torch
import torch.nn.functional as F


def sdpa_attention(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    is_causal: bool = False,
) -> torch.Tensor:
    """PyTorch SDPA wrapper.

    On CUDA, PyTorch may dispatch to optimized attention kernels depending on
    dtype, tensor shape, and backend availability.
    """

    return F.scaled_dot_product_attention(q, k, v, is_causal=is_causal)


if __name__ == "__main__":
    q = torch.randn(1, 4, 8, 16)
    output = sdpa_attention(q, q, q)
    print(f"output.shape={tuple(output.shape)}")

