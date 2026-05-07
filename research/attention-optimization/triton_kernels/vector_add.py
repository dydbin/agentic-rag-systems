from __future__ import annotations


def main() -> None:
    try:
        import torch
        import triton
        import triton.language as tl
    except ImportError:
        print("Install torch and triton to run this kernel.")
        return

    @triton.jit
    def add_kernel(x_ptr, y_ptr, out_ptr, n_elements, block_size: tl.constexpr):
        pid = tl.program_id(axis=0)
        offsets = pid * block_size + tl.arange(0, block_size)
        mask = offsets < n_elements
        x = tl.load(x_ptr + offsets, mask=mask)
        y = tl.load(y_ptr + offsets, mask=mask)
        tl.store(out_ptr + offsets, x + y, mask=mask)

    n_elements = 1024
    x = torch.randn(n_elements, device="cuda")
    y = torch.randn(n_elements, device="cuda")
    out = torch.empty_like(x)
    grid = lambda meta: (triton.cdiv(n_elements, meta["block_size"]),)
    add_kernel[grid](x, y, out, n_elements, block_size=256)
    print(torch.max(torch.abs(out - (x + y))).item())


if __name__ == "__main__":
    main()

