import pytest

from tdxlocalkit.core.confidence import CrackStatus, FileFormat
from tdxlocalkit.core.filespec import FileSpec
from tdxlocalkit.core.registry import FileSpecRegistry


def make_spec(name: str, domain: str = "security") -> FileSpec:
    return FileSpec(
        name=name,
        domain=domain,
        format=FileFormat.FIXED_BINARY,
        relative_paths=(f"T0002/hq_cache/{name}.dat",),
        status=CrackStatus.PARTIAL,
    )


def test_registry_register_and_get():
    registry = FileSpecRegistry()
    spec = make_spec("tnf")

    registry.register(spec)

    assert registry.get("tnf") is spec
    assert registry.require("tnf") is spec
    assert registry.names() == ["tnf"]
    assert registry.all() == [spec]


def test_registry_duplicate_rejected():
    registry = FileSpecRegistry()
    spec = make_spec("tnf")

    registry.register(spec)

    with pytest.raises(ValueError):
        registry.register(spec)


def test_registry_replace():
    registry = FileSpecRegistry()
    spec1 = make_spec("tnf")
    spec2 = make_spec("tnf")

    registry.register(spec1)
    registry.register(spec2, replace=True)

    assert registry.get("tnf") is spec2


def test_registry_require_missing():
    registry = FileSpecRegistry()

    with pytest.raises(KeyError):
        registry.require("missing")


def test_registry_by_domain():
    registry = FileSpecRegistry()
    spec1 = make_spec("tnf", domain="security")
    spec2 = make_spec("day", domain="marketdata")

    registry.register(spec1)
    registry.register(spec2)

    assert registry.by_domain("security") == [spec1]
    assert registry.by_domain("marketdata") == [spec2]


def test_registry_clear():
    registry = FileSpecRegistry()
    registry.register(make_spec("tnf"))

    registry.clear()

    assert registry.all() == []
