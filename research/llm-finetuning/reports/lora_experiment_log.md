# LoRA Experiment Log

| model | method | rank | trainable_params | max_seq_len | gpu_memory | eval_score | notes |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| base | none | - | 0 | 1024 | - | - | Baseline before adapter training |

## Notes

- Keep toy LoRA examples CPU-safe.
- Run real LoRA/QLoRA only with explicit CLI flags.
- Compare base vs adapter on groundedness, citation accuracy, latency, and answer style.

