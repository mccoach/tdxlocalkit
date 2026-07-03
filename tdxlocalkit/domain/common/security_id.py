"""SecurityId model."""

from __future__ import annotations

import re
from dataclasses import dataclass

from tdxlocalkit.core.errors import TdxValidationError
from tdxlocalkit.domain.common.market import Market

_STANDARD_RE = re.compile(r"^(?P<market>sh|sz|bj)\.(?P<code>\d{6})$", re.IGNORECASE)
_STEM_RE = re.compile(r"^(?P<market>sh|sz|bj)(?P<code>\d{6})$", re.IGNORECASE)
_SUFFIX_RE = re.compile(r"^(?P<code>\d{6})\.(?P<market>sh|sz|bj)$", re.IGNORECASE)


@dataclass(frozen=True)
class SecurityId:
    """Unique security identifier based on market and 6-digit code."""

    market: Market
    code: str

    def __post_init__(self) -> None:
        if not isinstance(self.market, Market):
            raise TdxValidationError(f"market must be a Market instance, got: {self.market!r}")

        if not isinstance(self.code, str):
            raise TdxValidationError(f"code must be a string, got: {self.code!r}")

        if not re.fullmatch(r"\d{6}", self.code):
            raise TdxValidationError(f"code must be 6 digits, got: {self.code!r}")

    @property
    def standard(self) -> str:
        """Standard string representation, for example 'sh.600519'."""

        return f"{self.market.prefix}.{self.code}"

    @property
    def tdx_stem(self) -> str:
        """TDX file stem, for example 'sh600519'."""

        return f"{self.market.prefix}{self.code}"

    def filename(self, ext: str) -> str:
        """Return TDX file name with extension.

        Examples:
            sid.filename("day") -> "sh600519.day"
            sid.filename(".day") -> "sh600519.day"
        """

        normalized_ext = ext[1:] if ext.startswith(".") else ext
        if not normalized_ext:
            raise TdxValidationError("filename extension must not be empty.")
        return f"{self.tdx_stem}.{normalized_ext}"

    def __str__(self) -> str:
        """Return standard string representation."""

        return self.standard

    @classmethod
    def from_string(cls, value: str) -> SecurityId:
        """Parse SecurityId from supported string forms.

        Supported:
            sh.600519
            sh600519
            SH600519
            600519.sh
            600519.SH

        Not supported:
            600519
        """

        if not isinstance(value, str):
            raise TdxValidationError(f"SecurityId input must be a string, got: {value!r}")

        normalized = value.strip()
        if not normalized:
            raise TdxValidationError("SecurityId input must not be empty.")

        for pattern in (_STANDARD_RE, _STEM_RE, _SUFFIX_RE):
            match = pattern.fullmatch(normalized)
            if match:
                market = Market.from_prefix(match.group("market"))
                code = match.group("code")
                return cls(market=market, code=code)

        raise TdxValidationError(
            "Invalid SecurityId format. Supported formats: "
            "'sh.600519', 'sh600519', 'SH600519', '600519.sh'. "
            "A bare 6-digit code is not supported because market cannot be inferred."
        )
