from tdxlocalkit.core.confidence import ApiStability, CrackStatus, FieldConfidence, FileFormat


def test_crack_status_values():
    assert CrackStatus.FULL.value == "full"
    assert CrackStatus.PARTIAL.value == "partial"
    assert CrackStatus.UNKNOWN.value == "unknown"
    assert CrackStatus.EXPERIMENTAL.value == "experimental"


def test_field_confidence_values():
    assert FieldConfidence.CONFIRMED.value == "confirmed"
    assert FieldConfidence.INFERRED.value == "inferred"
    assert FieldConfidence.UNKNOWN.value == "unknown"
    assert FieldConfidence.RESERVED.value == "reserved"


def test_file_format_values():
    assert FileFormat.FIXED_BINARY.value == "fixed_binary"
    assert FileFormat.ENCRYPTED_FIXED_BINARY.value == "encrypted_fixed_binary"
    assert FileFormat.TEXT.value == "text"
    assert FileFormat.INI_LIKE.value == "ini_like"
    assert FileFormat.DBF.value == "dbf"
    assert FileFormat.KLINE_BINARY.value == "kline_binary"


def test_api_stability_values():
    assert ApiStability.STABLE.value == "stable"
    assert ApiStability.EXPERIMENTAL.value == "experimental"
    assert ApiStability.INTERNAL.value == "internal"
    assert ApiStability.DEPRECATED.value == "deprecated"
