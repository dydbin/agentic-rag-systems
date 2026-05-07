# LoRA / QLoRA Fine-tuning

Goal: connect RAG logs to adapter fine-tuning.

## Lifecycle

1. User asks a question.
2. RAG system answers with citations.
3. User or evaluator marks the answer quality.
4. Good Q&A pairs become SFT examples.
5. LoRA or QLoRA trains an adapter.
6. Adapter is registered.
7. RAG answer generator can use the active adapter.
8. Base model and adapter model are evaluated.

## Experiment Table

| model | method | rank | trainable_params | max_seq_len | gpu_memory | eval_score |
| ----- | ------ | ---- | ---------------- | ----------- | ---------- | ---------- |
| base | none | - | 0 | 1024 | - | |
| base | LoRA | 8 | | 1024 | | |
| base | LoRA | 16 | | 1024 | | |
| base | QLoRA | 16 | | 1024 | | |

