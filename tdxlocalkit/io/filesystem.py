"""Filesystem helpers."""

from __future__ import annotations

from pathlib import Path

from tdxlocalkit.core.errors import (
    TdxFileFormatError,
    TdxFileNotFoundError,
    TdxRootNotFoundError,
)

PathLike = str | Path


def normalize_path(path: PathLike) -> Path:
    """Normalize a user provided filesystem path.

    The function intentionally uses ``resolve(strict=False)`` so a missing path
    does not leak a raw ``FileNotFoundError``. Existence is checked by callers
    that can raise project-specific errors with better diagnostics.
    """

    if isinstance(path, str):
        normalized = path.strip()
        if not normalized:
            raise TdxRootNotFoundError("TDX root path must not be empty.")
        return Path(normalized).expanduser().resolve(strict=False)

    if isinstance(path, Path):
        return path.expanduser().resolve(strict=False)

    raise TdxRootNotFoundError(f"TDX root path must be str or Path, got: {path!r}")


def ensure_file_exists(path: PathLike) -> Path:
    """Normalize a path and ensure it points to an existing regular file."""

    normalized = normalize_path(path)

    if not normalized.exists():
        raise TdxFileNotFoundError(f"TDX data file not found: {normalized}")

    if not normalized.is_file():
        raise TdxFileNotFoundError(f"TDX data path is not a file: {normalized}")

    return normalized


def get_file_size(path: PathLike) -> int:
    """Return file size in bytes."""

    file_path = ensure_file_exists(path)

    try:
        return file_path.stat().st_size
    except OSError as exc:
        raise TdxFileFormatError(f"Unable to stat TDX data file: {file_path}") from exc


def read_bytes(path: PathLike) -> bytes:
    """Read an entire binary file."""

    file_path = ensure_file_exists(path)

    try:
        return file_path.read_bytes()
    except OSError as exc:
        raise TdxFileFormatError(f"Unable to read TDX data file: {file_path}") from exc
