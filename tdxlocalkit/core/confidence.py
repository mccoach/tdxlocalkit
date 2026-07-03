"""Enums for file format status, field confidence and API stability."""

from __future__ import annotations

from enum import Enum


class CrackStatus(Enum):
    """Crack status of a TDX file format."""

    FULL = "full"
    PARTIAL = "partial"
    UNKNOWN = "unknown"
    EXPERIMENTAL = "experimental"


class FieldConfidence(Enum):
    """Confidence level of a parsed field."""

    CONFIRMED = "confirmed"
    INFERRED = "inferred"
    UNKNOWN = "unknown"
    RESERVED = "reserved"


class FileFormat(Enum):
    """General file format categories."""

    FIXED_BINARY = "fixed_binary"
    ENCRYPTED_FIXED_BINARY = "encrypted_fixed_binary"
    TEXT = "text"
    INI_LIKE = "ini_like"
    DBF = "dbf"
    KLINE_BINARY = "kline_binary"


class ApiStability(Enum):
    """Public API stability level."""

    STABLE = "stable"
    EXPERIMENTAL = "experimental"
    INTERNAL = "internal"
    DEPRECATED = "deprecated"
