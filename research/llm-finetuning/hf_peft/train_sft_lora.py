from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Opt-in PEFT LoRA SFT script.")
    parser.add_argument("--model-name", default="")
    parser.add_argument("--dataset-jsonl", default="")
    parser.add_argument("--output-dir", default="outputs/lora-adapter")
    parser.add_argument("--run", action="store_true", help="Actually start training.")
    args = parser.parse_args()

    if not args.run:
        print("Dry run only. Pass --run with an explicit --model-name and dataset path.")
        print("This prevents accidental large model downloads on the laptop.")
        return
    if not args.model_name or not args.dataset_jsonl:
        raise SystemExit("--model-name and --dataset-jsonl are required with --run")

    try:
        from datasets import load_dataset
        from peft import LoraConfig
        from transformers import AutoModelForCausalLM, AutoTokenizer
        from trl import SFTTrainer, SFTConfig
    except ImportError as exc:
        raise SystemExit(
            "Install transformers, datasets, peft, and trl before running real SFT."
        ) from exc

    tokenizer = AutoTokenizer.from_pretrained(args.model_name)
    model = AutoModelForCausalLM.from_pretrained(args.model_name)
    dataset = load_dataset("json", data_files=args.dataset_jsonl, split="train")
    peft_config = LoraConfig(
        r=8,
        lora_alpha=16,
        lora_dropout=0.05,
        target_modules=["q_proj", "v_proj"],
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

