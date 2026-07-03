"""Parse result models."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Generic, TypeVar

from tdxlocalkit.core.filespec import FileSpec

T = TypeVar("T")


@dataclass
class ParseWarning:
    """A non-fatal parse warning."""

    code: str
    message: str
    context: dict[str, Any] | None = None


@dataclass
class ParseError:
    """A parse error record.

    This is mainly used for batch or partial parsing scenarios.
    Fatal errors should still be raised as exceptions.
    """

    code: str
    message: str
    context: dict[str, Any] | None = None


@dataclass
class ParseResult(Generic[T]):
    """Standard parser return object."""

    records: list[T]
    metadata: dict[str, Any] = field(default_factory=dict)
    warnings: list[ParseWarning] = field(default_factory=list)
    errors: list[ParseError] = field(default_factory=list)
    source: str | None = None
    spec: FileSpec | None = None
    elapsed_ms: float | None = None

    def has_warnings(self) -> bool:
        """Return whether parse result contains warnings."""

        return bool(self.warnings)

    def has_errors(self) -> bool:
        """Return whether parse result contains non-fatal errors."""

        return bool(self.errors)

    def to_pandas(self):
        """Convert records to pandas DataFrame.

        pandas is an optional dependency and is imported lazily.
        """

        from tdxlocalkit.export.pandas import to_pandas

        return to_pandas(self.records)

    def to_polars(self):
        """Convert records to polars DataFrame.

        polars is an optional dependency and is imported lazily.
        """

        from tdxlocalkit.export.polars import to_polars

        return to_polars(self.records)

    def to_arrow(self):
        """Convert records to pyarrow Table.

        pyarrow is an optional dependency and is imported lazily.
        """

        from tdxlocalkit.export.arrow import to_arrow

        return to_arrow(self.records)
