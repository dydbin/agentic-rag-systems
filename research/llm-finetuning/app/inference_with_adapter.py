from __future__ import annotations


def build_prompt(context: str, question: str) -> str:
    return (
        "Answer using only the provided context.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\n"
        "Answer:"
    )


def generate_with_adapter_placeholder(context: str, question: str) -> str:
    """Placeholder until a real PEFT adapter is loaded."""

    prompt = build_prompt(context, question)
    return f"[adapter placeholder]\n{prompt}"

