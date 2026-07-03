from __future__ import annotations

from pathlib import Path

import pytest

from tdxlocalkit.core.errors import (
    TdxRootAmbiguousError,
    TdxRootNotFoundError,
    TdxRootWarning,
)
from tdxlocalkit.io.filesystem import normalize_path
from tdxlocalkit.io.path_resolver import (
    TdxRootDiagnostic,
    TdxRootLocator,
)


def create_tdx_root(path: Path) -> Path:
    (path / "T0002" / "hq_cache").mkdir(parents=True)
    (path / "vipdoc").mkdir(parents=True)
    return path


def test_normalize_path_accepts_path_object(tmp_path: Path) -> None:
    normalized = normalize_path(tmp_path)

    assert normalized == tmp_path.resolve(strict=False)


def test_normalize_path_strips_string_input(tmp_path: Path) -> None:
    normalized = normalize_path(f"  {tmp_path}  ")

    assert normalized == tmp_path.resolve(strict=False)


def test_normalize_path_rejects_empty_string() -> None:
    with pytest.raises(TdxRootNotFoundError):
        normalize_path("   ")


def test_valid_root_returns_current_path(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "random-name")

    located = TdxRootLocator().locate(root)

    assert located == root.resolve(strict=False)


def test_root_name_is_not_fixed(tmp_path: Path) -> None:
    names = [
        "mytdx",
        "通达信",
        "random-name",
        "tdx_data_2026",
    ]

    locator = TdxRootLocator()

    for name in names:
        root = create_tdx_root(tmp_path / name)

        assert locator.is_valid_root(root)
        assert locator.locate(root) == root.resolve(strict=False)


def test_missing_hq_cache_is_not_valid_root(tmp_path: Path) -> None:
    root = tmp_path / "broken"
    (root / "T0002").mkdir(parents=True)
    (root / "vipdoc").mkdir(parents=True)

    locator = TdxRootLocator()

    assert not locator.is_valid_root(root)


def test_missing_vipdoc_is_not_valid_root(tmp_path: Path) -> None:
    root = tmp_path / "broken"
    (root / "T0002" / "hq_cache").mkdir(parents=True)

    locator = TdxRootLocator()

    assert not locator.is_valid_root(root)


@pytest.mark.parametrize(
    "relative_subpath",
    [
        "vipdoc",
        "vipdoc/sh",
        "vipdoc/sh/lday",
        "T0002",
        "T0002/hq_cache",
    ],
)
def test_subdirectory_is_adjusted_upward_with_warning(
    tmp_path: Path,
    relative_subpath: str,
) -> None:
    root = create_tdx_root(tmp_path / "通达信")
    subdir = root / relative_subpath
    subdir.mkdir(parents=True, exist_ok=True)

    with pytest.warns(TdxRootWarning):
        located = TdxRootLocator().locate(subdir)

    assert located == root.resolve(strict=False)


def test_parent_directory_searches_direct_children_with_warning(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")

    with pytest.warns(TdxRootWarning):
        located = TdxRootLocator().locate(tmp_path)

    assert located == root.resolve(strict=False)


def test_parent_directory_with_multiple_roots_raises_ambiguous_error(tmp_path: Path) -> None:
    root_a = create_tdx_root(tmp_path / "tdx-a")
    root_b = create_tdx_root(tmp_path / "tdx-b")

    with pytest.raises(TdxRootAmbiguousError) as exc_info:
        TdxRootLocator().locate(tmp_path)

    message = str(exc_info.value)
    assert str(root_a.resolve(strict=False)) in message
    assert str(root_b.resolve(strict=False)) in message


def test_invalid_empty_directory_raises_not_found(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()

    with pytest.raises(TdxRootNotFoundError) as exc_info:
        TdxRootLocator().locate(empty)

    message = str(exc_info.value)
    assert "T0002/hq_cache" in message
    assert "vipdoc" in message


def test_missing_path_raises_project_error_not_file_not_found(tmp_path: Path) -> None:
    missing = tmp_path / "missing"

    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator().locate(missing)


def test_strict_mode_does_not_adjust_subdirectory(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")
    subdir = root / "vipdoc"
    subdir.mkdir(parents=True, exist_ok=True)

    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator(strict=True).locate(subdir)


def test_locate_strict_argument_overrides_constructor_default(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")
    subdir = root / "vipdoc"
    subdir.mkdir(parents=True, exist_ok=True)

    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator().locate(subdir, strict=True)


def test_auto_locate_false_does_not_adjust_subdirectory(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")
    subdir = root / "vipdoc"
    subdir.mkdir(parents=True, exist_ok=True)

    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator(auto_locate=False).locate(subdir)


def test_locate_auto_locate_argument_overrides_constructor_default(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")
    subdir = root / "vipdoc"
    subdir.mkdir(parents=True, exist_ok=True)

    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator().locate(subdir, auto_locate=False)


def test_diagnostic_report_for_valid_root(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")
    (root / "T0002" / "hq_cache" / "shs.tnf").touch()
    (root / "vipdoc" / "sh" / "lday").mkdir(parents=True)

    report = TdxRootDiagnostic().diagnose(root)

    assert report.is_valid_root
    assert report.exists
    assert report.is_dir
    assert report.required_features["T0002/hq_cache"]
    assert report.required_features["vipdoc"]
    assert report.optional_features["T0002/hq_cache/shs.tnf"]
    assert report.optional_features["vipdoc/sh/lday"]


def test_diagnostic_report_for_invalid_root_lists_missing_features(tmp_path: Path) -> None:
    root = tmp_path / "invalid"
    root.mkdir()

    report = TdxRootDiagnostic().diagnose(root)

    assert not report.is_valid_root
    assert report.missing_required_features == (
        "T0002/hq_cache",
        "vipdoc",
    )
    assert "T0002/hq_cache" in report.to_message()
    assert "vipdoc" in report.to_message()


def test_max_parent_depth_limits_upward_search(tmp_path: Path) -> None:
    root = create_tdx_root(tmp_path / "tdx-root")
    deep = root / "a" / "b" / "c" / "d" / "e"
    deep.mkdir(parents=True)

    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator(max_parent_depth=4).locate(deep)

    with pytest.warns(TdxRootWarning):
        located = TdxRootLocator(max_parent_depth=5).locate(deep)

    assert located == root.resolve(strict=False)


def test_negative_max_parent_depth_is_rejected() -> None:
    with pytest.raises(TdxRootNotFoundError):
        TdxRootLocator(max_parent_depth=-1)
