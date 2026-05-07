from __future__ import annotations


def chunk_text(text: str, chunk_size: int = 600, overlap: int = 80) -> list[str]:
    """Split text into small overlapping chunks.

    The overlap helps retrieval when an answer spans a chunk boundary. Defaults
    are intentionally small so the laptop CPU/RAM path stays comfortable.
    """

    clean_text = " ".join(text.split())
    if not clean_text:
        return []
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0:
        raise ValueError("overlap cannot be negative")
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks: list[str] = []
    start = 0
    while start < len(clean_text):
        end = min(start + chunk_size, len(clean_text))
        chunks.append(clean_text[start:end])
        if end == len(clean_text):
            break
        start = end - overlap
    return chunks

