from __future__ import annotations

import pytest

from tdxlocalkit.core.errors import TdxDecodeError, TdxValidationError
from tdxlocalkit.io.encoding import DecodedText, decode_text_with_fallback


def test_decode_text_with_first_encoding() -> None:
    result = decode_text_with_fallback("通达信".encode("gbk"), ("gbk", "utf-8"))

    assert result == DecodedText(text="通达信", encoding="gbk", used_fallback=False)


def test_decode_text_with_fallback() -> None:
    result = decode_text_with_fallback("通达信".encode("gbk"), ("utf-8", "gbk"))

    assert result.text == "通达信"
    assert result.encoding == "gbk"
    assert result.used_fallback


def test_decode_text_with_fallback_rejects_non_bytes() -> None:
    with pytest.raises(TdxValidationError):
        decode_text_with_fallback("abc")  # type: ignore[arg-type]


def test_decode_text_with_fallback_rejects_empty_encodings() -> None:
    with pytest.raises(TdxValidationError):
        decode_text_with_fallback(b"abc", ())


def test_decode_text_with_fallback_rejects_empty_encoding_name() -> None:
    with pytest.raises(TdxValidationError):
        decode_text_with_fallback(b"abc", ("",))


def test_decode_text_with_fallback_raises_decode_error() -> None:
    with pytest.raises(TdxDecodeError):
        decode_text_with_fallback(b"\xff", ("utf-8",))
