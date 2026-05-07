from __future__ import annotations

import argparse
import math

import torch
from torch import nn


class LoRAProjection(nn.Module):
    """LoRA adapter placed on top of a frozen attention projection."""

    def __init__(self, dim: int, rank: int = 4, alpha: float = 8.0) -> None:
        super().__init__()
        self.base = nn.Linear(dim, dim, bias=False)
        self.lora_a = nn.Linear(dim, rank, bias=False)
        self.lora_b = nn.Linear(rank, dim, bias=False)
        self.scaling = alpha / rank

        for parameter in self.base.parameters():
            parameter.requires_grad = False
        nn.init.normal_(self.lora_a.weight, std=0.02)
        nn.init.zeros_(self.lora_b.weight)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.base(x) + self.lora_b(self.lora_a(x)) * self.scaling


class TinyAttentionWithLoRA(nn.Module):
    def __init__(self, embed_dim: int, rank: int) -> None:
        super().__init__()
        self.q_proj = LoRAProjection(embed_dim, rank=rank)
        self.k_proj = nn.Linear(embed_dim, embed_dim, bias=False)
        self.v_proj = nn.Linear(embed_dim, embed_dim, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x shape: [batch_size, sequence_length, embedding_dimension]
        q = self.q_proj(x)
        k = self.k_proj(x)
        v = self.v_proj(x)

        scores = q @ k.transpose(-2, -1) / math.sqrt(q.shape[-1])
        weights = torch.softmax(scores, dim=-1)
        context = weights @ v

        print(f"x.shape={tuple(x.shape)}")
        print(f"q.shape={tuple(q.shape)}")
        print(f"k.shape={tuple(k.shape)}")
        print(f"v.shape={tuple(v.shape)}")
        print(f"scores.shape={tuple(scores.shape)}")
        print(f"weights.shape={tuple(weights.shape)}")
        print(f"context.shape={tuple(context.shape)}")
        return context


def main() -> None:
    parser = argparse.ArgumentParser(description="LoRA on a toy attention projection.")
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--seq-len", type=int, default=5)
    parser.add_argument("--embed-dim", type=int, default=16)
    parser.add_argument("--rank", type=int, default=4)
    args = parser.parse_args()

    torch.manual_seed(42)
    model = TinyAttentionWithLoRA(args.embed_dim, rank=args.rank)
    x = torch.randn(args.batch_size, args.seq_len, args.embed_dim)
    context = model(x)
    print(f"trainable_parameters={sum(p.numel() for p in model.parameters() if p.requires_grad)}")
    print(f"output_mean={context.mean().item():.6f}")


if __name__ == "__main__":
    main()

