"""Text decoding helpers."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from tdxlocalkit.core.errors import TdxDecodeError, TdxValidationError

DEFAULT_ENCODINGS = (
    "gbk",
    "utf-8",
    "cp936",
    "latin1",
)


@dataclass(frozen=True)
class DecodedText:
    """Decoded text with encoding metadata."""

    text: str
    encoding: str
    used_fallback: bool = False


def decode_text_with_fallback(
    data: bytes,
    encodings: Sequence[str] = DEFAULT_ENCODINGS,
) -> DecodedText:
    """Decode bytes using the first working encoding."""

    if not isinstance(data, bytes):
        raise TdxValidationError(f"data must be bytes, got: {data!r}")

    if not encodings:
        raise TdxValidationError("encodings must not be empty.")

    errors: list[str] = []
    for index, encoding in enumerate(encodings):
        if not encoding:
            raise TdxValidationError("encodings must not contain empty encoding name.")

        try:
            return DecodedText(
                text=data.decode(encoding),
                encoding=encoding,
                used_fallback=index > 0,
            )
        except UnicodeDecodeError as exc:
            errors.append(f"{encoding}: {exc}")

    raise TdxDecodeError(
        "Unable to decode text with provided encodings. "
        f"encodings={tuple(encodings)!r}; errors={errors!r}"
    )
