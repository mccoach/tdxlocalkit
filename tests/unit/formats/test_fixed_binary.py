from __future__ import annotations

import pytest

from tdxlocalkit.core.errors import TdxFileFormatError, TdxValidationError
from tdxlocalkit.formats.fixed_binary import (
    FixedRecordLayout,
    calculate_fixed_record_count,
    split_fixed_records,
    validate_fixed_record_file,
)


def test_fixed_record_layout_calculates_record_count() -> None:
    layout = FixedRecordLayout(header_size=2, record_size=3)

    assert layout.record_count(11) == 3


def test_fixed_record_layout_validates_file_size() -> None:
    layout = FixedRecordLayout(header_size=2, record_size=3)

    layout.validate_file_size(11)


def test_fixed_record_layout_rejects_invalid_sizes() -> None:
    with pytest.raises(TdxValidationError):
        FixedRecordLayout(header_size=-1, record_size=3)

    with pytest.raises(TdxValidationError):
        FixedRecordLayout(header_size=0, record_size=0)


def test_validate_fixed_record_file_rejects_unaligned_size() -> None:
    with pytest.raises(TdxFileFormatError):
        validate_fixed_record_file(10, header_size=2, record_size=3)


def test_validate_fixed_record_file_rejects_file_smaller_than_header() -> None:
    with pytest.raises(TdxFileFormatError):
        validate_fixed_record_file(1, header_size=2, record_size=3)


def test_calculate_fixed_record_count() -> None:
    assert calculate_fixed_record_count(14, header_size=2, record_size=4) == 3


def test_split_fixed_records() -> None:
    records = split_fixed_records(b"HEaaaabbbb", header_size=2, record_size=4)

    assert records == [b"aaaa", b"bbbb"]


def test_split_fixed_records_rejects_non_bytes() -> None:
    with pytest.raises(TdxValidationError):
        split_fixed_records("abc", header_size=0, record_size=1)  # type: ignore[arg-type]
