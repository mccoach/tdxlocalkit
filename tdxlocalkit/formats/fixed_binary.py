"""Helpers for fixed-size binary record files."""

from __future__ import annotations

from dataclasses import dataclass

from tdxlocalkit.core.errors import TdxFileFormatError, TdxValidationError


@dataclass(frozen=True)
class FixedRecordLayout:
    """Layout metadata for fixed-size binary records."""

    header_size: int
    record_size: int

    def __post_init__(self) -> None:
        if self.header_size < 0:
            raise TdxValidationError(f"header_size must be non-negative, got: {self.header_size!r}")
        if self.record_size <= 0:
            raise TdxValidationError(f"record_size must be positive, got: {self.record_size!r}")

    def validate_file_size(self, file_size: int) -> None:
        """Validate that file size matches this fixed-record layout."""

        validate_fixed_record_file(
            file_size,
            header_size=self.header_size,
            record_size=self.record_size,
        )

    def record_count(self, file_size: int) -> int:
        """Calculate record count for a file size."""

        return calculate_fixed_record_count(
            file_size,
            header_size=self.header_size,
            record_size=self.record_size,
        )


def validate_fixed_record_file(
    file_size: int,
    *,
    header_size: int,
    record_size: int,
) -> None:
    """Validate fixed-record file size."""

    _validate_sizes(file_size=file_size, header_size=header_size, record_size=record_size)

    payload_size = file_size - header_size
    if payload_size % record_size != 0:
        raise TdxFileFormatError(
            "Fixed-record file size is not aligned: "
            f"file_size={file_size}, header_size={header_size}, record_size={record_size}"
        )


def calculate_fixed_record_count(
    file_size: int,
    *,
    header_size: int,
    record_size: int,
) -> int:
    """Calculate record count for a fixed-record file."""

    validate_fixed_record_file(
        file_size,
        header_size=header_size,
        record_size=record_size,
    )
    return (file_size - header_size) // record_size


def split_fixed_records(
    data: bytes,
    *,
    header_size: int,
    record_size: int,
) -> list[bytes]:
    """Split bytes into fixed-size records after an optional header."""

    if not isinstance(data, bytes):
        raise TdxValidationError(f"data must be bytes, got: {data!r}")

    validate_fixed_record_file(
        len(data),
        header_size=header_size,
        record_size=record_size,
    )

    payload = data[header_size:]
    return [
        payload[offset : offset + record_size] for offset in range(0, len(payload), record_size)
    ]


def _validate_sizes(*, file_size: int, header_size: int, record_size: int) -> None:
    if file_size < 0:
        raise TdxValidationError(f"file_size must be non-negative, got: {file_size!r}")
    if header_size < 0:
        raise TdxValidationError(f"header_size must be non-negative, got: {header_size!r}")
    if record_size <= 0:
        raise TdxValidationError(f"record_size must be positive, got: {record_size!r}")
    if file_size < header_size:
        raise TdxFileFormatError(
            f"file_size must be greater than or equal to header_size: "
            f"file_size={file_size}, header_size={header_size}"
        )
