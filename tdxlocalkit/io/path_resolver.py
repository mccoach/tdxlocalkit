"""TDX root path locating and diagnostics."""

from __future__ import annotations

import warnings
from dataclasses import dataclass
from pathlib import Path

from tdxlocalkit.core.errors import (
    TdxRootAmbiguousError,
    TdxRootNotFoundError,
    TdxRootWarning,
)
from tdxlocalkit.io.filesystem import PathLike, normalize_path

REQUIRED_ROOT_FEATURES = (
    "T0002/hq_cache",
    "vipdoc",
)

OPTIONAL_ROOT_FEATURES = (
    "T0002/hq_cache/shs.tnf",
    "T0002/hq_cache/szs.tnf",
    "T0002/hq_cache/needini.dat",
    "vipdoc/sh/lday",
    "vipdoc/sz/lday",
)

DEFAULT_MAX_PARENT_DEPTH = 4


@dataclass(frozen=True)
class TdxRootCandidate:
    """A possible TDX root directory."""

    path: Path
    source: str
    distance: int = 0


@dataclass(frozen=True)
class TdxRootDiagnosticReport:
    """Diagnostic result for a possible TDX root path."""

    path: Path
    exists: bool
    is_dir: bool
    required_features: dict[str, bool]
    optional_features: dict[str, bool]

    @property
    def is_valid_root(self) -> bool:
        """Return whether all required root features are present."""

        return self.exists and self.is_dir and all(self.required_features.values())

    @property
    def missing_required_features(self) -> tuple[str, ...]:
        """Return missing required feature paths."""

        return tuple(
            feature for feature, is_present in self.required_features.items() if not is_present
        )

    @property
    def present_optional_features(self) -> tuple[str, ...]:
        """Return present optional feature paths."""

        return tuple(
            feature for feature, is_present in self.optional_features.items() if is_present
        )

    def to_message(self) -> str:
        """Return a human-readable diagnostic message."""

        required_lines = [
            f"- {feature}: {'found' if is_present else 'missing'}"
            for feature, is_present in self.required_features.items()
        ]
        optional_lines = [
            f"- {feature}: {'found' if is_present else 'missing'}"
            for feature, is_present in self.optional_features.items()
        ]

        return "\n".join(
            [
                f"TDX root diagnostic for: {self.path}",
                f"- path exists: {self.exists}",
                f"- is directory: {self.is_dir}",
                "Required features:",
                *required_lines,
                "Optional features:",
                *optional_lines,
            ]
        )


class TdxRootDiagnostic:
    """Create diagnostic reports for TDX root paths."""

    def diagnose(self, path: PathLike) -> TdxRootDiagnosticReport:
        """Diagnose whether a path looks like a TDX root."""

        normalized = normalize_path(path)
        exists = normalized.exists()
        is_dir = normalized.is_dir() if exists else False

        required_features = {
            feature: (normalized / feature).is_dir() for feature in REQUIRED_ROOT_FEATURES
        }
        optional_features = {
            feature: (normalized / feature).exists() for feature in OPTIONAL_ROOT_FEATURES
        }

        return TdxRootDiagnosticReport(
            path=normalized,
            exists=exists,
            is_dir=is_dir,
            required_features=required_features,
            optional_features=optional_features,
        )


class TdxRootLocator:
    """Locate and validate TDX root directories."""

    def __init__(
        self,
        *,
        auto_locate: bool = True,
        strict: bool = False,
        max_parent_depth: int = DEFAULT_MAX_PARENT_DEPTH,
    ) -> None:
        if max_parent_depth < 0:
            raise TdxRootNotFoundError(
                f"max_parent_depth must be non-negative, got: {max_parent_depth!r}"
            )

        self.auto_locate = auto_locate
        self.strict = strict
        self.max_parent_depth = max_parent_depth
        self._diagnostic = TdxRootDiagnostic()

    def is_valid_root(self, path: PathLike) -> bool:
        """Return whether the path is a valid TDX root."""

        try:
            report = self._diagnostic.diagnose(path)
        except TdxRootNotFoundError:
            return False
        return report.is_valid_root

    def locate(
        self,
        path: PathLike,
        *,
        auto_locate: bool | None = None,
        strict: bool | None = None,
    ) -> Path:
        """Locate a valid TDX root directory.

        Default mode accepts a subdirectory or a parent directory and adjusts it
        to the unique valid TDX root with ``TdxRootWarning``.

        ``strict=True`` or ``auto_locate=False`` only accepts an exact root.
        """

        normalized = normalize_path(path)
        effective_auto_locate = self.auto_locate if auto_locate is None else auto_locate
        effective_strict = self.strict if strict is None else strict

        if self.is_valid_root(normalized):
            return normalized

        if effective_strict or not effective_auto_locate:
            self._raise_not_found(normalized)

        parent_candidates = self._find_parent_candidates(normalized)
        if parent_candidates:
            return self._select_adjusted_candidate(
                original=normalized,
                candidates=parent_candidates,
                direction="parent",
            )

        child_candidates = self._find_child_candidates(normalized)
        if child_candidates:
            return self._select_adjusted_candidate(
                original=normalized,
                candidates=child_candidates,
                direction="child",
            )

        self._raise_not_found(normalized)

    def _find_parent_candidates(self, path: Path) -> list[TdxRootCandidate]:
        candidates: list[TdxRootCandidate] = []
        current = path

        for distance in range(1, self.max_parent_depth + 1):
            parent = current.parent
            if parent == current:
                break

            if self.is_valid_root(parent):
                candidates.append(
                    TdxRootCandidate(
                        path=parent,
                        source="parent",
                        distance=distance,
                    )
                )

            current = parent

        return candidates

    def _find_child_candidates(self, path: Path) -> list[TdxRootCandidate]:
        if not path.exists() or not path.is_dir():
            return []

        candidates: list[TdxRootCandidate] = []
        for child in path.iterdir():
            if child.is_dir() and self.is_valid_root(child):
                candidates.append(
                    TdxRootCandidate(
                        path=child.resolve(strict=False),
                        source="child",
                        distance=1,
                    )
                )

        return candidates

    def _select_adjusted_candidate(
        self,
        *,
        original: Path,
        candidates: list[TdxRootCandidate],
        direction: str,
    ) -> Path:
        unique_paths = sorted({candidate.path for candidate in candidates}, key=str)

        if len(unique_paths) > 1:
            candidate_lines = "\n".join(f"- {candidate}" for candidate in unique_paths)
            raise TdxRootAmbiguousError(
                "Multiple TDX root candidates were found. "
                "Please pass the exact TDX root path.\n"
                f"Original path: {original}\n"
                f"Candidates:\n{candidate_lines}"
            )

        selected = unique_paths[0]
        self._warn_adjusted(
            original=original,
            selected=selected,
            direction=direction,
        )
        return selected

    def _warn_adjusted(self, *, original: Path, selected: Path, direction: str) -> None:
        warnings.warn(
            "Input path was adjusted to a TDX root directory. "
            f"Original path: {original}; "
            f"adjusted path: {selected}; "
            f"search direction: {direction}.",
            TdxRootWarning,
            stacklevel=3,
        )

    def _raise_not_found(self, path: Path) -> None:
        report = self._diagnostic.diagnose(path)
        raise TdxRootNotFoundError(
            "Valid TDX root directory was not found.\n"
            f"{report.to_message()}\n"
            "A valid TDX root must contain both required directories: "
            "T0002/hq_cache/ and vipdoc/."
        )
