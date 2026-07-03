"""Base parser abstraction."""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Generic, TypeVar

from tdxlocalkit.core.result import ParseResult

T = TypeVar("T")


class Parser(ABC, Generic[T]):
    """Base class for all file structure parsers.

    Parser only parses concrete file paths. It must not locate or auto-correct
    the TDX root directory.
    """

    @abstractmethod
    def parse(self, source: str | Path, **kwargs: Any) -> ParseResult[T]:
        """Parse a concrete file path."""
