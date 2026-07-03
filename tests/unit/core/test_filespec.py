import pytest

from tdxlocalkit.core.confidence import CrackStatus, FileFormat
from tdxlocalkit.core.filespec import FileSpec


def test_filespec_create():
    spec = FileSpec(
        name="tnf",
        domain="security",
        format=FileFormat.FIXED_BINARY,
        relative_paths=(
            "T0002/hq_cache/shs.tnf",
            "T0002/hq_cache/szs.tnf",
        ),
        status=CrackStatus.PARTIAL,
        encoding="gbk",
        endian="little",
        header_size=50,
        record_size=360,
    )

    assert spec.name == "tnf"
    assert spec.domain == "security"
    assert spec.format is FileFormat.FIXED_BINARY
    assert spec.status is CrackStatus.PARTIAL
    assert spec.header_size == 50
    assert spec.record_size == 360


def test_filespec_reject_empty_name():
    with pytest.raises(ValueError):
        FileSpec(
            name="",
            domain="security",
            format=FileFormat.FIXED_BINARY,
            relative_paths=("T0002/hq_cache/shs.tnf",),
            status=CrackStatus.PARTIAL,
        )


def test_filespec_reject_empty_relative_paths():
    with pytest.raises(ValueError):
        FileSpec(
            name="tnf",
            domain="security",
            format=FileFormat.FIXED_BINARY,
            relative_paths=(),
            status=CrackStatus.PARTIAL,
        )


def test_filespec_reject_absolute_like_path():
    with pytest.raises(ValueError):
        FileSpec(
            name="tnf",
            domain="security",
            format=FileFormat.FIXED_BINARY,
            relative_paths=("/T0002/hq_cache/shs.tnf",),
            status=CrackStatus.PARTIAL,
        )


def test_filespec_reject_drive_path():
    with pytest.raises(ValueError):
        FileSpec(
            name="tnf",
            domain="security",
            format=FileFormat.FIXED_BINARY,
            relative_paths=("D:/tdx/T0002/hq_cache/shs.tnf",),
            status=CrackStatus.PARTIAL,
        )
