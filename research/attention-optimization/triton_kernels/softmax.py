from __future__ import annotations


def main() -> None:
    try:
        import torch
        import triton
        import triton.language as tl
    except ImportError:
        print("Install torch and triton to run this fused softmax example.")
        return

    @triton.jit
    def softmax_kernel(x_ptr, out_ptr, n_cols: tl.constexpr, block_size: tl.constexpr):
        row = tl.program_id(axis=0)
        offsets = tl.arange(0, block_size)
        mask = offsets < n_cols
        x = tl.load(x_ptr + row * n_cols + offsets, mask=mask, other=-float("inf"))
        x = x - tl.max(x, axis=0)
        numerator = tl.exp(x)
        denominator = tl.sum(numerator, axis=0)
        out = numerator / denominator
        tl.store(out_ptr + row * n_cols + offsets, out, mask=mask)

    rows, cols = 4, 128
    x = torch.randn(rows, cols, device="cuda")
    out = torch.empty_like(x)
    grid = (rows,)
    softmax_kernel[grid](x, out, cols, block_size=triton.next_power_of_2(cols))
    print(torch.max(torch.abs(out - torch.softmax(x, dim=-1))).item())


if __name__ == "__main__":
    main()

