"""Filesystem helpers."""

from __future__ import annotations

from pathlib import Path

from tdxlocalkit.core.errors import TdxRootNotFoundError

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
