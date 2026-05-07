# Attention Optimization Track

This module studies why long RAG context increases attention cost.

The path is staged:

1. Naive scaled dot-product attention in PyTorch.
2. Causal attention for decoder-style language models.
3. PyTorch SDPA via `torch.nn.functional.scaled_dot_product_attention`.
4. Optional FlashAttention wrapper.
5. Triton toy kernels.
6. CUDA C++ toy kernels.

Defaults are small and CPU-safe. CUDA benchmarks are opt-in.

