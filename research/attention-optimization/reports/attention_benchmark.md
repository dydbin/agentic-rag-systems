# Attention Benchmark Notes

| mode | batch | seq_len | dtype | latency_ms | memory_mb | speedup |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| naive | 1 | 256 | fp32 | - | - | 1.0x |
| sdpa | 1 | 256 | fp32 | - | - | - |
| flash | 1 | 256 | fp16 | - | - | - |

## What to Observe

- Naive attention materializes a `[batch, heads, seq_len, seq_len]` score matrix.
- Longer RAG context increases `seq_len`, so memory and latency rise quickly.
- `torch.cuda.synchronize()` is required for honest CUDA timing because kernels launch asynchronously.
- SDPA and FlashAttention reduce memory traffic through optimized kernels and tiling.

