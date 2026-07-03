from __future__ import annotations

from pathlib import Path

import pytest

from tdxlocalkit.core.errors import TdxFileNotFoundError
from tdxlocalkit.io.filesystem import ensure_file_exists, get_file_size, read_bytes


def test_ensure_file_exists_returns_normalized_file_path(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abc")

    assert ensure_file_exists(file_path) == file_path.resolve(strict=False)


def test_ensure_file_exists_raises_project_error_for_missing_file(tmp_path: Path) -> None:
    with pytest.raises(TdxFileNotFoundError):
        ensure_file_exists(tmp_path / "missing.bin")


def test_ensure_file_exists_rejects_directory(tmp_path: Path) -> None:
    with pytest.raises(TdxFileNotFoundError):
        ensure_file_exists(tmp_path)


def test_get_file_size(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abcdef")

    assert get_file_size(file_path) == 6


def test_read_bytes(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"tdx")

    assert read_bytes(file_path) == b"tdx"
