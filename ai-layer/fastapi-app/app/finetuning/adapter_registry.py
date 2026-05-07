from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AdapterRecord:
    name: str
    base_model: str
    path: str
    active: bool = False
    notes: str = ""


class AdapterRegistry:
    """In-memory registry used before the Spring/MySQL API is implemented."""

    def __init__(self) -> None:
        self._records: dict[str, AdapterRecord] = {}
        self._active_name: str | None = None

    def register(self, record: AdapterRecord) -> None:
        self._records[record.name] = record

    def activate(self, name: str) -> AdapterRecord:
        if name not in self._records:
            raise KeyError(f"unknown adapter: {name}")
        self._active_name = name
        active = self._records[name]
        self._records[name] = AdapterRecord(
            name=active.name,
            base_model=active.base_model,
            path=active.path,
            active=True,
            notes=active.notes,
        )
        return self._records[name]

    def list_adapters(self) -> list[AdapterRecord]:
        return list(self._records.values())

