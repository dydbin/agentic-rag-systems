from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from attention.flash_attention_wrapper import flash_attention, flash_attention_available
from attention.naive_attention import scaled_dot_product_attention
from attention.sdpa_attention import sdpa_attention


def choose_device(requested: str) -> torch.device:
    if requested == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(requested)


def synchronize_if_needed(device: torch.device) -> None:
    # CUDA kernels launch asynchronously. synchronize waits so timing measures
    # actual GPU work instead of only kernel launch overhead.
    if device.type == "cuda":
        torch.cuda.synchronize()


def measure(fn, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor, warmup: int, runs: int) -> float:
    for _ in range(warmup):
        fn(q, k, v)
    synchronize_if_needed(q.device)

    started = time.perf_counter()
    for _ in range(runs):
        fn(q, k, v)
    synchronize_if_needed(q.device)
    return ((time.perf_counter() - started) / runs) * 1000.0


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare attention implementations.")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--heads", type=int, default=4)
    parser.add_argument("--seq-len", type=int, default=256)
    parser.add_argument("--head-dim", type=int, default=64)
    parser.add_argument("--runs", type=int, default=10)
    parser.add_argument("--warmup", type=int, default=3)
    parser.add_argument("--dtype", choices=["fp32", "fp16", "bf16"], default="fp32")
    args = parser.parse_args()

    device = choose_device(args.device)
    dtype = {
        "fp32": torch.float32,
        "fp16": torch.float16,
        "bf16": torch.bfloat16,
    }[args.dtype]
    if device.type == "cpu" and dtype == torch.float16:
        print("fp16 on CPU is not useful here; using fp32.")
        dtype = torch.float32

    shape = (args.batch_size, args.heads, args.seq_len, args.head_dim)
    q = torch.randn(shape, device=device, dtype=dtype)
    k = torch.randn(shape, device=device, dtype=dtype)
    v = torch.randn(shape, device=device, dtype=dtype)

    print("mode,batch,heads,seq_len,head_dim,dtype,device,latency_ms")
    naive_ms = measure(
        lambda q_, k_, v_: scaled_dot_product_attention(q_, k_, v_)[0],
        q,
        k,
        v,
        args.warmup,
        args.runs,
    )
    print(
        f"naive,{args.batch_size},{args.heads},{args.seq_len},"
        f"{args.head_dim},{dtype},{device},{naive_ms:.3f}"
    )

    sdpa_ms = measure(sdpa_attention, q, k, v, args.warmup, args.runs)
    print(
        f"sdpa,{args.batch_size},{args.heads},{args.seq_len},"
        f"{args.head_dim},{dtype},{device},{sdpa_ms:.3f}"
    )

    if device.type == "cuda" and flash_attention_available():
        flash_ms = measure(flash_attention, q, k, v, args.warmup, args.runs)
        print(
            f"flash,{args.batch_size},{args.heads},{args.seq_len},"
            f"{args.head_dim},{dtype},{device},{flash_ms:.3f}"
        )


if __name__ == "__main__":
    main()

