"""Shared constants and validation helpers for TDX K-line binary files."""

from __future__ import annotations

from tdxlocalkit.formats.fixed_binary import (
    calculate_fixed_record_count,
    validate_fixed_record_file,
)

KLINE_RECORD_SIZE = 32
DAY_RECORD_SIZE = KLINE_RECORD_SIZE
MINUTE_RECORD_SIZE = KLINE_RECORD_SIZE


def validate_kline_file_size(
    file_size: int,
    *,
    record_size: int = KLINE_RECORD_SIZE,
) -> None:
    """Validate a K-line file size."""

    validate_fixed_record_file(
        file_size,
        header_size=0,
        record_size=record_size,
    )


def calculate_kline_record_count(
    file_size: int,
    *,
    record_size: int = KLINE_RECORD_SIZE,
) -> int:
    """Calculate K-line record count from file size."""

    return calculate_fixed_record_count(
        file_size,
        header_size=0,
        record_size=record_size,
    )
