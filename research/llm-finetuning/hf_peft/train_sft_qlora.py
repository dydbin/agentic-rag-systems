from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Opt-in QLoRA SFT script.")
    parser.add_argument("--model-name", default="")
    parser.add_argument("--dataset-jsonl", default="")
    parser.add_argument("--output-dir", default="outputs/qlora-adapter")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()

    if not args.run:
        print("Dry run only. Pass --run to start QLoRA training on a suitable GPU.")
        return
    if not args.model_name or not args.dataset_jsonl:
        raise SystemExit("--model-name and --dataset-jsonl are required with --run")

    try:
        import torch
        from datasets import load_dataset
        from peft import LoraConfig
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        from trl import SFTTrainer, SFTConfig
    except ImportError as exc:
        raise SystemExit(
            "Install torch, transformers, datasets, peft, trl, and bitsandbytes."
        ) from exc

    if not torch.cuda.is_available():
        raise SystemExit("QLoRA is intended for CUDA. Use the desktop GPU.")

    quant_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.bfloat16,
    )
    tokenizer = AutoTokenizer.from_pretrained(args.model_name)
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name,
        quantization_config=quant_config,
        device_map="auto",
    )
    dataset = load_dataset("json", data_files=args.dataset_jsonl, split="train")
    peft_config = LoraConfig(
        r=16,
        lora_alpha=32,
        lora_dropout=0.05,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
        task_type="CAUSAL_LM",
    )
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=dataset,
        peft_config=peft_config,
        args=SFTConfig(output_dir=args.output_dir, max_seq_length=1024),
    )
    trainer.train()
    trainer.save_model(args.output_dir)


if __name__ == "__main__":
    main()

