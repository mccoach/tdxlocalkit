from __future__ import annotations

import pytest

from tdxlocalkit.core.errors import TdxFileFormatError
from tdxlocalkit.formats.ini_like import iter_ini_like_lines, parse_ini_like_text


def test_iter_ini_like_lines() -> None:
    text = """
# comment
[2026]
NUM=2
Y1=20260101
Y2 = 20261001
"""

    lines = list(iter_ini_like_lines(text))

    assert len(lines) == 3
    assert lines[0].section == "2026"
    assert lines[0].key == "NUM"
    assert lines[0].value == "2"
    assert lines[1].key == "Y1"
    assert lines[2].key == "Y2"


def test_parse_ini_like_text() -> None:
    text = """
global=value
[2026]
NUM=1
Y1=20260101
"""

    parsed = parse_ini_like_text(text)

    assert parsed[""]["global"] == "value"
    assert parsed["2026"]["NUM"] == "1"
    assert parsed["2026"]["Y1"] == "20260101"


def test_iter_ini_like_lines_rejects_invalid_line() -> None:
    with pytest.raises(TdxFileFormatError):
        list(iter_ini_like_lines("[2026]\ninvalid-line"))


def test_iter_ini_like_lines_rejects_empty_section() -> None:
    with pytest.raises(TdxFileFormatError):
        list(iter_ini_like_lines("[]\nA=B"))


def test_iter_ini_like_lines_rejects_empty_key() -> None:
    with pytest.raises(TdxFileFormatError):
        list(iter_ini_like_lines("=value"))
