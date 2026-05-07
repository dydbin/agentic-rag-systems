from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Small environment-based settings object.

    This avoids pulling in a heavy configuration framework while the project is
    still in the learning/MVP phase.
    """

    app_name: str = "personal-moe-agentic-rag-ai-layer"
    embedding_dim: int = 128
    vector_store: str = "custom"
    qdrant_url: str = "http://localhost:6333"
    custom_vector_db_url: str = ""
    log_level: str = "INFO"

    @classmethod
    def load(cls) -> "Settings":
        return cls(
            app_name=os.getenv("AI_LAYER_APP_NAME", cls.app_name),
            embedding_dim=int(os.getenv("EMBEDDING_DIM", str(cls.embedding_dim))),
            vector_store=os.getenv("VECTOR_STORE", cls.vector_store),
            qdrant_url=os.getenv("QDRANT_URL", cls.qdrant_url),
            custom_vector_db_url=os.getenv(
                "CUSTOM_VECTOR_DB_URL", cls.custom_vector_db_url
            ),
            log_level=os.getenv("LOG_LEVEL", cls.log_level),
        )


settings = Settings.load()
