from __future__ import annotations

import pytest

from tdxlocalkit.core.errors import TdxFileFormatError
from tdxlocalkit.formats.kline_binary import (
    DAY_RECORD_SIZE,
    KLINE_RECORD_SIZE,
    MINUTE_RECORD_SIZE,
    calculate_kline_record_count,
    validate_kline_file_size,
)


def test_kline_record_size_constants() -> None:
    assert KLINE_RECORD_SIZE == 32
    assert DAY_RECORD_SIZE == 32
    assert MINUTE_RECORD_SIZE == 32


def test_validate_kline_file_size() -> None:
    validate_kline_file_size(64)


def test_validate_kline_file_size_rejects_unaligned_size() -> None:
    with pytest.raises(TdxFileFormatError):
        validate_kline_file_size(65)


def test_calculate_kline_record_count() -> None:
    assert calculate_kline_record_count(96) == 3
