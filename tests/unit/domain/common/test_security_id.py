from __future__ import annotations

import pytest

from tdxlocalkit.core.errors import TdxValidationError
from tdxlocalkit.domain.common import Market, SecurityId


def test_security_id_properties() -> None:
    sid = SecurityId(Market.SH, "600519")

    assert sid.market is Market.SH
    assert sid.code == "600519"
    assert sid.standard == "sh.600519"
    assert sid.tdx_stem == "sh600519"
    assert sid.filename("day") == "sh600519.day"
    assert sid.filename(".day") == "sh600519.day"
    assert str(sid) == "sh.600519"


@pytest.mark.parametrize(
    ("value", "market", "code"),
    [
        ("sh.600519", Market.SH, "600519"),
        ("sz.000001", Market.SZ, "000001"),
        ("bj.920001", Market.BJ, "920001"),
        ("sh600519", Market.SH, "600519"),
        ("SH600519", Market.SH, "600519"),
        ("600519.sh", Market.SH, "600519"),
        ("600519.SH", Market.SH, "600519"),
        (" sz000001 ", Market.SZ, "000001"),
    ],
)
def test_security_id_from_string_supported(value: str, market: Market, code: str) -> None:
    sid = SecurityId.from_string(value)

    assert sid.market is market
    assert sid.code == code


@pytest.mark.parametrize(
    "value",
    [
        "600519",
        "xx.600519",
        "sh.abc123",
        "sh.60051",
        "sh.6005199",
        "600519.xx",
        "",
        "   ",
        "abc",
    ],
)
def test_security_id_from_string_invalid(value: str) -> None:
    with pytest.raises(TdxValidationError):
        SecurityId.from_string(value)


def test_security_id_reject_invalid_code() -> None:
    with pytest.raises(TdxValidationError):
        SecurityId(Market.SH, "60051")


def test_security_id_reject_non_market() -> None:
    with pytest.raises(TdxValidationError):
        SecurityId("sh", "600519")  # type: ignore[arg-type]


def test_security_id_filename_reject_empty_ext() -> None:
    sid = SecurityId(Market.SH, "600519")

    with pytest.raises(TdxValidationError):
        sid.filename("")
