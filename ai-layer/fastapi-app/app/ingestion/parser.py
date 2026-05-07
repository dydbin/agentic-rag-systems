from __future__ import annotations

from pathlib import Path


def parse_plain_text(text: str) -> str:
    """Return normalized plain text.

    PDF/OCR/parser integrations belong here later. Keeping this plain function
    makes the first RAG path easy to debug.
    """

    return "\n".join(line.strip() for line in text.splitlines() if line.strip())


def parse_text_file(path: str | Path) -> str:
    return parse_plain_text(Path(path).read_text(encoding="utf-8"))

