"""I/O helpers for TDXLocalKit."""

from tdxlocalkit.io.binary_reader import iter_fixed_records, read_binary_file, read_bytes_range
from tdxlocalkit.io.encoding import DEFAULT_ENCODINGS, DecodedText, decode_text_with_fallback
from tdxlocalkit.io.filesystem import ensure_file_exists, get_file_size, normalize_path, read_bytes
from tdxlocalkit.io.path_resolver import (
    TdxRootCandidate,
    TdxRootDiagnostic,
    TdxRootDiagnosticReport,
    TdxRootLocator,
)
from tdxlocalkit.io.text_reader import read_text, read_text_with_fallback

__all__ = [
    "DEFAULT_ENCODINGS",
    "DecodedText",
    "TdxRootCandidate",
    "TdxRootDiagnostic",
    "TdxRootDiagnosticReport",
    "TdxRootLocator",
    "decode_text_with_fallback",
    "ensure_file_exists",
    "get_file_size",
    "iter_fixed_records",
    "normalize_path",
    "read_binary_file",
    "read_bytes",
    "read_bytes_range",
    "read_text",
    "read_text_with_fallback",
]
