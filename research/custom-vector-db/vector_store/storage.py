from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from vector_store.collection import CollectionConfig, Point, VectorCollection


class CollectionStorage:
    """Persist collections using vectors.npy + metadata.jsonl.

    This mirrors how a simple vector DB might keep dense vectors separate from
    metadata, while still being easy to inspect with common tools.
    """

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.collections: dict[str, VectorCollection] = {}

    def create_collection(
        self,
        name: str,
        dim: int,
        metric: str = "cosine",
    ) -> VectorCollection:
        if name in self.collections:
            return self.collections[name]
        collection = VectorCollection(CollectionConfig(name=name, dim=dim, metric=metric))
        self.collections[name] = collection
        self.save_collection(name)
        return collection

    def get_collection(self, name: str) -> VectorCollection:
        if name not in self.collections:
            raise KeyError(f"unknown collection: {name}")
        return self.collections[name]

    def load_all(self) -> None:
        for path in self.root.iterdir():
            if path.is_dir() and (path / "config.json").exists():
                self.collections[path.name] = self._load_collection(path)

    def save_collection(self, name: str) -> None:
        collection = self.get_collection(name)
        path = self.root / name
        path.mkdir(parents=True, exist_ok=True)
        (path / "config.json").write_text(
            json.dumps(collection.config.__dict__, indent=2),
            encoding="utf-8",
        )

        points = collection.all_points()
        vectors = np.asarray([point.vector for point in points], dtype=np.float32)
        if vectors.size == 0:
            vectors = np.empty((0, collection.config.dim), dtype=np.float32)
        np.save(path / "vectors.npy", vectors)

        with (path / "metadata.jsonl").open("w", encoding="utf-8") as file:
            for point in points:
                file.write(
                    json.dumps(
                        {"id": point.id, "payload": point.payload},
                        ensure_ascii=False,
                    )
                    + "\n"
                )

    def _load_collection(self, path: Path) -> VectorCollection:
        config = CollectionConfig(**json.loads((path / "config.json").read_text()))
        collection = VectorCollection(config)

        vectors_path = path / "vectors.npy"
        metadata_path = path / "metadata.jsonl"
        if not vectors_path.exists() or not metadata_path.exists():
            return collection

        vectors = np.load(vectors_path)
        points: list[Point] = []
        with metadata_path.open("r", encoding="utf-8") as file:
            for index, line in enumerate(file):
                if not line.strip():
                    continue
                record = json.loads(line)
                points.append(
                    Point(
                        id=str(record["id"]),
                        vector=vectors[index].astype(float).tolist(),
                        payload=record.get("payload", {}),
                    )
                )
        collection.upsert(points)
        return collection

