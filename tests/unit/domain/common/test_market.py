from __future__ import annotations

import pytest

from tdxlocalkit.core.errors import TdxValidationError
from tdxlocalkit.domain.common import Market


def test_market_properties() -> None:
    assert Market.SZ.id == 0
    assert Market.SH.id == 1
    assert Market.BJ.id == 2

    assert Market.SZ.prefix == "sz"
    assert Market.SH.prefix == "sh"
    assert Market.BJ.prefix == "bj"

    assert Market.SZ.tnf_file == "szs.tnf"
    assert Market.SH.tnf_file == "shs.tnf"
    assert Market.BJ.tnf_file == "bjs.tnf"


def test_market_from_id() -> None:
    assert Market.from_id(0) is Market.SZ
    assert Market.from_id(1) is Market.SH
    assert Market.from_id(2) is Market.BJ


def test_market_from_id_invalid() -> None:
    with pytest.raises(TdxValidationError):
        Market.from_id(9)


def test_market_from_prefix() -> None:
    assert Market.from_prefix("sz") is Market.SZ
    assert Market.from_prefix("sh") is Market.SH
    assert Market.from_prefix("bj") is Market.BJ
    assert Market.from_prefix("SH") is Market.SH
    assert Market.from_prefix(" sh ") is Market.SH


def test_market_from_prefix_invalid() -> None:
    with pytest.raises(TdxValidationError):
        Market.from_prefix("xx")


def test_market_from_tnf_file() -> None:
    assert Market.from_tnf_file("szs.tnf") is Market.SZ
    assert Market.from_tnf_file("shs.tnf") is Market.SH
    assert Market.from_tnf_file("bjs.tnf") is Market.BJ
    assert Market.from_tnf_file("SHS.TNF") is Market.SH


def test_market_from_tnf_file_invalid() -> None:
    with pytest.raises(TdxValidationError):
        Market.from_tnf_file("unknown.tnf")
