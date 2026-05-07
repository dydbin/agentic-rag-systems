from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class AdapterInfo:
    name: str
    base_model: str
    adapter_path: str
    task: str = "rag-answering"
    active: bool = False


class JsonAdapterRegistry:
    def __init__(self, path: str | Path = "outputs/adapter_registry.json") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[AdapterInfo]:
        if not self.path.exists():
            return []
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return [AdapterInfo(**item) for item in data]

    def save(self, adapters: list[AdapterInfo]) -> None:
        self.path.write_text(
            json.dumps([asdict(adapter) for adapter in adapters], indent=2),
            encoding="utf-8",
        )

    def register(self, adapter: AdapterInfo) -> None:
        adapters = [item for item in self.load() if item.name != adapter.name]
        adapters.append(adapter)
        self.save(adapters)

