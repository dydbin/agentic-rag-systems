from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


def to_instruction_example(question: str, answer: str, context: str) -> dict[str, str]:
    return {
        "instruction": "Answer the question using the provided context.",
        "input": f"Context:\n{context}\n\nQuestion:\n{question}",
        "output": answer,
    }


def write_jsonl(examples: Iterable[dict[str, str]], output_path: str | Path) -> int:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8") as file:
        for example in examples:
            file.write(json.dumps(example, ensure_ascii=False) + "\n")
            count += 1
    return count

