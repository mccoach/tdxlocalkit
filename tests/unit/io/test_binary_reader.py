from __future__ import annotations

from pathlib import Path

import pytest

from tdxlocalkit.core.errors import TdxFileFormatError, TdxValidationError
from tdxlocalkit.io.binary_reader import iter_fixed_records, read_binary_file, read_bytes_range


def test_read_binary_file(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abcdef")

    assert read_binary_file(file_path) == b"abcdef"


def test_read_bytes_range(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abcdef")

    assert read_bytes_range(file_path, 2, 3) == b"cde"


def test_read_bytes_range_rejects_negative_offset(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abcdef")

    with pytest.raises(TdxValidationError):
        read_bytes_range(file_path, -1, 1)


def test_read_bytes_range_rejects_negative_size(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abcdef")

    with pytest.raises(TdxValidationError):
        read_bytes_range(file_path, 0, -1)


def test_read_bytes_range_rejects_short_read(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abc")

    with pytest.raises(TdxFileFormatError):
        read_bytes_range(file_path, 1, 4)


def test_iter_fixed_records(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"HEADaaaabbbbcccc")

    records = list(iter_fixed_records(file_path, header_size=4, record_size=4))

    assert records == [b"aaaa", b"bbbb", b"cccc"]


def test_iter_fixed_records_rejects_partial_record(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"HEADaaaabb")

    with pytest.raises(TdxFileFormatError):
        list(iter_fixed_records(file_path, header_size=4, record_size=4))


def test_iter_fixed_records_rejects_invalid_sizes(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.bin"
    file_path.write_bytes(b"abc")

    with pytest.raises(TdxValidationError):
        list(iter_fixed_records(file_path, header_size=-1, record_size=1))

    with pytest.raises(TdxValidationError):
        list(iter_fixed_records(file_path, header_size=0, record_size=0))
