"""Market enum and conversion helpers."""

from __future__ import annotations

from enum import Enum

from tdxlocalkit.core.errors import TdxValidationError


class Market(Enum):
    """TDX market."""

    SZ = 0
    SH = 1
    BJ = 2

    @property
    def id(self) -> int:
        """TDX numeric market id."""

        return self.value

    @property
    def prefix(self) -> str:
        """TDX lowercase market prefix."""

        return {
            Market.SZ: "sz",
            Market.SH: "sh",
            Market.BJ: "bj",
        }[self]

    @property
    def tnf_file(self) -> str:
        """Corresponding TNF file name."""

        return {
            Market.SZ: "szs.tnf",
            Market.SH: "shs.tnf",
            Market.BJ: "bjs.tnf",
        }[self]

    @classmethod
    def from_id(cls, value: int) -> Market:
        """Create Market from TDX numeric market id."""

        for market in cls:
            if market.value == value:
                return market
        raise TdxValidationError(f"Unsupported market id: {value!r}")

    @classmethod
    def from_prefix(cls, value: str) -> Market:
        """Create Market from prefix such as 'sh', 'sz', 'bj'."""

        normalized = value.strip().lower()
        mapping = {
            "sz": cls.SZ,
            "sh": cls.SH,
            "bj": cls.BJ,
        }
        if normalized not in mapping:
            raise TdxValidationError(f"Unsupported market prefix: {value!r}")
        return mapping[normalized]

    @classmethod
    def from_tnf_file(cls, value: str) -> Market:
        """Create Market from TNF file name."""

        normalized = value.strip().lower()
        mapping = {
            "szs.tnf": cls.SZ,
            "shs.tnf": cls.SH,
            "bjs.tnf": cls.BJ,
        }
        if normalized not in mapping:
            raise TdxValidationError(f"Unsupported TNF file name: {value!r}")
        return mapping[normalized]
