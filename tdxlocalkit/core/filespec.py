"""FileSpec definition for supported TDX files."""

from __future__ import annotations

from dataclasses import dataclass

from tdxlocalkit.core.confidence import CrackStatus, FileFormat


@dataclass(frozen=True)
class FileSpec:
    """Metadata specification for a supported TDX file format.

    All paths in ``relative_paths`` must be relative to the TDX root directory.
    They must not contain any user-specific installation root.
    """

    name: str
    domain: str
    format: FileFormat
    relative_paths: tuple[str, ...]
    status: CrackStatus
    encoding: str | None = None
    endian: str | None = None
    header_size: int | None = None
    record_size: int | None = None
    description: str | None = None
    related_files: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("FileSpec.name must not be empty.")
        if not self.domain:
            raise ValueError("FileSpec.domain must not be empty.")
        if not self.relative_paths:
            raise ValueError("FileSpec.relative_paths must not be empty.")

        for path in self.relative_paths:
            if not path:
                raise ValueError("FileSpec.relative_paths must not contain empty path.")
            if path.startswith("/") or path.startswith("\\"):
                raise ValueError(
                    f"FileSpec path must be relative to TDX root, got absolute-like path: {path}"
                )
            if ":" in path:
                raise ValueError(
                    f"FileSpec path must not contain drive or installation root: {path}"
                )
