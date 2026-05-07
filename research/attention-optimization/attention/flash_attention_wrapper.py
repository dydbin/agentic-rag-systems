from __future__ import annotations

import torch


def flash_attention_available() -> bool:
    try:
        import flash_attn  # noqa: F401
    except ImportError:
        return False
    return True


def flash_attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> torch.Tensor:
    """Optional FlashAttention wrapper.

    flash-attn uses [batch, seq_len, heads, head_dim], while this project uses
    [batch, heads, seq_len, head_dim] elsewhere. The transpose keeps the public
    shape consistent for benchmarks.
    """

    try:
        from flash_attn import flash_attn_func
    except ImportError as exc:
        raise RuntimeError("flash-attn is not installed.") from exc

    q_flash = q.transpose(1, 2).contiguous()
    k_flash = k.transpose(1, 2).contiguous()
    v_flash = v.transpose(1, 2).contiguous()
    output = flash_attn_func(q_flash, k_flash, v_flash)
    return output.transpose(1, 2).contiguous()

