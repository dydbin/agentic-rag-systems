# CUDA-aware Attention Optimization

Goal: connect RAG context length to attention cost.

## Question

When `top_k` increases, prompt context becomes longer. How do latency and memory
change for naive attention, PyTorch SDPA, FlashAttention, Triton kernels, and
toy CUDA kernels?

## Benchmark Table

| mode | batch | seq_len | dtype | latency_ms | memory_mb | speedup |
| ---- | ----- | ------- | ----- | ---------- | --------- | ------- |
| naive | 4 | 512 | fp32 | | | 1.0x |
| sdpa | 4 | 512 | fp16 | | | |
| flash | 4 | 512 | fp16 | | | |

