from __future__ import annotations

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare a base model and PEFT adapter.")
    parser.add_argument("--model-name", default="")
    parser.add_argument("--adapter-path", default="")
    parser.add_argument("--prompt", default="Explain what RAG is in one paragraph.")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()

    if not args.run:
        print("Dry run only. Pass --run with explicit model and adapter paths.")
        return
    if not args.model_name or not args.adapter_path:
        raise SystemExit("--model-name and --adapter-path are required with --run")

    try:
        import torch
        from peft import PeftModel
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError as exc:
        raise SystemExit("Install torch, transformers, and peft first.") from exc

    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(args.model_name)
    base_model = AutoModelForCausalLM.from_pretrained(args.model_name).to(device)
    adapter_model = PeftModel.from_pretrained(base_model, args.adapter_path).to(device)

    inputs = tokenizer(args.prompt, return_tensors="pt").to(device)
    with torch.no_grad():
        output_ids = adapter_model.generate(**inputs, max_new_tokens=128)
    print(tokenizer.decode(output_ids[0], skip_special_tokens=True))


if __name__ == "__main__":
    main()

