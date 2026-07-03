"""Helpers for simple INI-like text files."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

from tdxlocalkit.core.errors import TdxFileFormatError


@dataclass(frozen=True)
class IniLikeLine:
    """A parsed INI-like key-value line."""

    section: str | None
    key: str
    value: str
    line_no: int
    raw: str


def iter_ini_like_lines(text: str) -> Iterator[IniLikeLine]:
    """Iterate key-value lines from a simple INI-like text."""

    current_section: str | None = None

    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()

        if not stripped or stripped.startswith(("#", ";")):
            continue

        if stripped.startswith("[") and stripped.endswith("]"):
            section = stripped[1:-1].strip()
            if not section:
                raise TdxFileFormatError(f"Empty INI-like section at line {line_no}.")
            current_section = section
            continue

        if "=" not in stripped:
            raise TdxFileFormatError(f"Invalid INI-like line {line_no}: {raw_line!r}")

        key, value = stripped.split("=", 1)
        key = key.strip()
        value = value.strip()

        if not key:
            raise TdxFileFormatError(f"Empty INI-like key at line {line_no}.")

        yield IniLikeLine(
            section=current_section,
            key=key,
            value=value,
            line_no=line_no,
            raw=raw_line,
        )


def parse_ini_like_text(text: str) -> dict[str, dict[str, str]]:
    """Parse simple INI-like text into nested dictionaries."""

    result: dict[str, dict[str, str]] = {}

    for item in iter_ini_like_lines(text):
        section = item.section or ""
        result.setdefault(section, {})[item.key] = item.value

    return result
