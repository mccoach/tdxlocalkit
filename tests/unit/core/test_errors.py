from tdxlocalkit.core.errors import (
    TdxCryptoError,
    TdxDecodeError,
    TdxError,
    TdxFileFormatError,
    TdxFileNotFoundError,
    TdxRootAmbiguousError,
    TdxRootError,
    TdxRootNotFoundError,
    TdxRootWarning,
    TdxUnsupportedFormatError,
    TdxValidationError,
    TdxWarning,
)


def test_error_inheritance():
    assert issubclass(TdxRootError, TdxError)
    assert issubclass(TdxRootNotFoundError, TdxRootError)
    assert issubclass(TdxRootAmbiguousError, TdxRootError)
    assert issubclass(TdxFileNotFoundError, TdxError)
    assert issubclass(TdxFileFormatError, TdxError)
    assert issubclass(TdxDecodeError, TdxError)
    assert issubclass(TdxValidationError, TdxError)
    assert issubclass(TdxUnsupportedFormatError, TdxError)
    assert issubclass(TdxCryptoError, TdxError)


def test_warning_inheritance():
    assert issubclass(TdxRootWarning, TdxWarning)
    assert issubclass(TdxWarning, UserWarning)
