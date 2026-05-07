from __future__ import annotations

import argparse

import torch
from torch import nn


def choose_device(requested: str) -> torch.device:
    if requested == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(requested)


class LoRALinear(nn.Module):
    """Linear layer with a frozen base weight and trainable low-rank adapter.

    LoRA updates a large matrix through two small matrices:
    input -> A -> B -> output. Only A and B are trained.
    """

    def __init__(self, in_features: int, out_features: int, rank: int, alpha: float) -> None:
        super().__init__()
        self.base = nn.Linear(in_features, out_features)
        self.lora_a = nn.Linear(in_features, rank, bias=False)
        self.lora_b = nn.Linear(rank, out_features, bias=False)
        self.scaling = alpha / rank

        for parameter in self.base.parameters():
            parameter.requires_grad = False

        nn.init.kaiming_uniform_(self.lora_a.weight, a=5**0.5)
        nn.init.zeros_(self.lora_b.weight)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        base_output = self.base(x)
        lora_update = self.lora_b(self.lora_a(x)) * self.scaling
        return base_output + lora_update


def main() -> None:
    parser = argparse.ArgumentParser(description="Tiny LoRA Linear example.")
    parser.add_argument("--steps", type=int, default=200)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--rank", type=int, default=4)
    parser.add_argument("--alpha", type=float, default=8.0)
    parser.add_argument("--lr", type=float, default=1e-2)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    args = parser.parse_args()

    torch.manual_seed(42)
    device = choose_device(args.device)

    in_features = 16
    out_features = 4
    target = nn.Linear(in_features, out_features).to(device)
    model = LoRALinear(in_features, out_features, args.rank, args.alpha).to(device)
    optimizer = torch.optim.AdamW(
        [parameter for parameter in model.parameters() if parameter.requires_grad],
        lr=args.lr,
    )
    loss_fn = nn.MSELoss()

    print(f"device={device}")
    print(f"trainable_parameters={sum(p.numel() for p in model.parameters() if p.requires_grad)}")

    for step in range(1, args.steps + 1):
        x = torch.randn(args.batch_size, in_features, device=device)
        with torch.no_grad():
            y = target(x)

        # zero_grad clears old gradients before the next backward pass.
        optimizer.zero_grad(set_to_none=True)
        prediction = model(x)
        loss = loss_fn(prediction, y)
        # backward computes gradients for the trainable LoRA matrices.
        loss.backward()
        optimizer.step()

        if step == 1 or step % 50 == 0:
            print(f"step={step} loss={loss.item():.6f}")


if __name__ == "__main__":
    main()

