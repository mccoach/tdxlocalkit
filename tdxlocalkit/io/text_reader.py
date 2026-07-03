"""Text file reading helpers."""

from __future__ import annotations

from collections.abc import Sequence

from tdxlocalkit.core.errors import TdxDecodeError, TdxFileFormatError
from tdxlocalkit.io.encoding import DEFAULT_ENCODINGS, DecodedText, decode_text_with_fallback
from tdxlocalkit.io.filesystem import PathLike, ensure_file_exists, read_bytes


def read_text(path: PathLike, *, encoding: str = "utf-8") -> str:
    """Read a text file with a specific encoding."""

    file_path = ensure_file_exists(path)

    try:
        return file_path.read_text(encoding=encoding)
    except UnicodeDecodeError as exc:
        raise TdxDecodeError(f"Unable to decode text file {file_path} with {encoding!r}") from exc
    except OSError as exc:
        raise TdxFileFormatError(f"Unable to read text file: {file_path}") from exc


def read_text_with_fallback(
    path: PathLike,
    encodings: Sequence[str] = DEFAULT_ENCODINGS,
) -> DecodedText:
    """Read a text file and decode it using fallback encodings."""

    return decode_text_with_fallback(read_bytes(path), encodings)
