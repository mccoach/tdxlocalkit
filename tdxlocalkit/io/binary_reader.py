"""Binary file reading helpers."""

from __future__ import annotations

from collections.abc import Iterator

from tdxlocalkit.core.errors import TdxFileFormatError, TdxValidationError
from tdxlocalkit.io.filesystem import PathLike, ensure_file_exists, get_file_size, read_bytes


def read_binary_file(path: PathLike) -> bytes:
    """Read an entire binary file."""

    return read_bytes(path)


def read_bytes_range(path: PathLike, offset: int, size: int) -> bytes:
    """Read a byte range from a binary file."""

    if offset < 0:
        raise TdxValidationError(f"offset must be non-negative, got: {offset!r}")
    if size < 0:
        raise TdxValidationError(f"size must be non-negative, got: {size!r}")

    file_path = ensure_file_exists(path)
    file_size = get_file_size(file_path)

    if offset > file_size:
        raise TdxFileFormatError(
            f"offset is beyond file size: offset={offset}, file_size={file_size}, path={file_path}"
        )

    try:
        with file_path.open("rb") as file:
            file.seek(offset)
            data = file.read(size)
    except OSError as exc:
        raise TdxFileFormatError(f"Unable to read byte range from file: {file_path}") from exc

    if len(data) != size:
        raise TdxFileFormatError(
            "Unable to read requested byte range: "
            f"offset={offset}, size={size}, actual={len(data)}, path={file_path}"
        )

    return data


def iter_fixed_records(
    path: PathLike,
    *,
    header_size: int = 0,
    record_size: int,
) -> Iterator[bytes]:
    """Iterate fixed-size binary records after an optional header."""

    if header_size < 0:
        raise TdxValidationError(f"header_size must be non-negative, got: {header_size!r}")
    if record_size <= 0:
        raise TdxValidationError(f"record_size must be positive, got: {record_size!r}")

    file_path = ensure_file_exists(path)
    file_size = get_file_size(file_path)

    if file_size < header_size:
        raise TdxFileFormatError(
            f"file size is smaller than header size: "
            f"file_size={file_size}, header_size={header_size}, path={file_path}"
        )

    try:
        with file_path.open("rb") as file:
            file.seek(header_size)
            while True:
                record = file.read(record_size)
                if not record:
                    break
                if len(record) != record_size:
                    raise TdxFileFormatError(
                        "Encountered partial fixed-size record: "
                        f"expected={record_size}, actual={len(record)}, path={file_path}"
                    )
                yield record
    except OSError as exc:
        raise TdxFileFormatError(f"Unable to iterate fixed records from file: {file_path}") from exc
