from __future__ import annotations


def main() -> None:
    try:
        import torch
    except ImportError:
        print("Install torch to run this matmul baseline.")
        return

    print("Triton matmul TODO: implement tiled block matmul after vector_add and softmax.")
    a = torch.randn(64, 64)
    b = torch.randn(64, 64)
    c = a @ b
    print(f"torch_matmul_shape={tuple(c.shape)}")


if __name__ == "__main__":
    main()

