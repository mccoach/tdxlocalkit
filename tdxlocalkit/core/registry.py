"""Lightweight FileSpec registry."""

from __future__ import annotations

from dataclasses import dataclass, field

from tdxlocalkit.core.filespec import FileSpec


@dataclass
class FileSpecRegistry:
    """A lightweight registry for supported FileSpec objects."""

    _specs: dict[str, FileSpec] = field(default_factory=dict)

    def register(self, spec: FileSpec, *, replace: bool = False) -> None:
        """Register a FileSpec."""

        if spec.name in self._specs and not replace:
            raise ValueError(f"FileSpec already registered: {spec.name}")
        self._specs[spec.name] = spec

    def get(self, name: str) -> FileSpec | None:
        """Get a FileSpec by name."""

        return self._specs.get(name)

    def require(self, name: str) -> FileSpec:
        """Get a FileSpec by name or raise KeyError."""

        if name not in self._specs:
            raise KeyError(f"FileSpec not registered: {name}")
        return self._specs[name]

    def all(self) -> list[FileSpec]:
        """Return all registered FileSpecs."""

        return list(self._specs.values())

    def names(self) -> list[str]:
        """Return all registered FileSpec names."""

        return list(self._specs.keys())

    def by_domain(self, domain: str) -> list[FileSpec]:
        """Return FileSpecs by domain."""

        return [spec for spec in self._specs.values() if spec.domain == domain]

    def clear(self) -> None:
        """Clear all registered FileSpecs."""

        self._specs.clear()


default_registry = FileSpecRegistry()
