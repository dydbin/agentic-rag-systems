# LLM Fine-tuning Track

This module connects RAG logs to adapter fine-tuning.

The track is intentionally split into two layers:

1. `from_scratch/`: tiny PyTorch LoRA examples for understanding the idea.
2. `hf_peft/`: opt-in Hugging Face PEFT/TRL scripts for real LoRA or QLoRA.

Toy scripts are safe for a 16GB RAM CPU laptop. Real model fine-tuning should be
started explicitly on the desktop GPU.

