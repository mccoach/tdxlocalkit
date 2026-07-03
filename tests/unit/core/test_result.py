from tdxlocalkit.core.result import ParseError, ParseResult, ParseWarning


def test_parse_warning():
    warning = ParseWarning(
        code="UNKNOWN_FIELD_NONZERO",
        message="unknown field is non-zero",
        context={"field": "unknown_8"},
    )

    assert warning.code == "UNKNOWN_FIELD_NONZERO"
    assert warning.context == {"field": "unknown_8"}


def test_parse_error():
    error = ParseError(
        code="BAD_RECORD",
        message="bad record",
        context={"index": 1},
    )

    assert error.code == "BAD_RECORD"
    assert error.context == {"index": 1}


def test_parse_result_defaults():
    result = ParseResult(records=[1, 2, 3])

    assert result.records == [1, 2, 3]
    assert result.metadata == {}
    assert result.warnings == []
    assert result.errors == []
    assert result.source is None
    assert result.spec is None
    assert result.elapsed_ms is None
    assert not result.has_warnings()
    assert not result.has_errors()


def test_parse_result_with_warnings_and_errors():
    result = ParseResult(
        records=[],
        warnings=[ParseWarning(code="W", message="warning")],
        errors=[ParseError(code="E", message="error")],
    )

    assert result.has_warnings()
    assert result.has_errors()
