from __future__ import annotations

from pathlib import Path

import pytest

from tdxlocalkit.core.errors import TdxDecodeError
from tdxlocalkit.io.text_reader import read_text, read_text_with_fallback


def test_read_text_with_specific_encoding(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.txt"
    file_path.write_text("hello", encoding="utf-8")

    assert read_text(file_path, encoding="utf-8") == "hello"


def test_read_text_raises_decode_error(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.txt"
    file_path.write_bytes("通达信".encode("gbk"))

    with pytest.raises(TdxDecodeError):
        read_text(file_path, encoding="utf-8")


def test_read_text_with_fallback(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.txt"
    file_path.write_bytes("通达信".encode("gbk"))

    result = read_text_with_fallback(file_path, ("utf-8", "gbk"))

    assert result.text == "通达信"
    assert result.encoding == "gbk"
    assert result.used_fallback
