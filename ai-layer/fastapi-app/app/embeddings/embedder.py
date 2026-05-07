from __future__ import annotations

import hashlib
import re

import numpy as np


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_가-힣]+")


class HashEmbeddingModel:
    """Deterministic toy embedder for local CPU-first development.

    Real projects should use a sentence embedding model. For this portfolio
    scaffold, the hash embedder keeps the RAG pipeline runnable without
    downloading model weights.
    """

    def __init__(self, dim: int = 128) -> None:
        self.dim = dim

    def embed(self, text: str) -> list[float]:
        vector = np.zeros(self.dim, dtype=np.float32)
        tokens = TOKEN_PATTERN.findall(text.lower())
        if not tokens:
            return vector.tolist()

        for token in tokens:
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            bucket = int.from_bytes(digest[:4], "little") % self.dim
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[bucket] += sign

        norm = float(np.linalg.norm(vector))
        if norm > 0:
            vector /= norm
        return vector.tolist()

    def embed_many(self, texts: list[str]) -> list[list[float]]:
        return [self.embed(text) for text in texts]

