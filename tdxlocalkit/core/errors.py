"""Project-wide exceptions and warnings."""

from __future__ import annotations


class TdxError(Exception):
    """Base exception for all TDXLocalKit errors."""


class TdxRootError(TdxError):
    """Base exception for TDX root locating errors."""


class TdxRootNotFoundError(TdxRootError):
    """Raised when a valid TDX root directory cannot be found."""


class TdxRootAmbiguousError(TdxRootError):
    """Raised when multiple possible TDX root directories are found."""


class TdxFileNotFoundError(TdxError):
    """Raised when a required TDX data file is missing."""


class TdxFileFormatError(TdxError):
    """Raised when a TDX data file has an invalid or unsupported structure."""


class TdxDecodeError(TdxError):
    """Raised when text or binary content cannot be decoded."""


class TdxValidationError(TdxError):
    """Raised when user input or parsed data fails validation."""


class TdxUnsupportedFormatError(TdxError):
    """Raised when a file format is not supported."""


class TdxCryptoError(TdxError):
    """Raised when decryption or crypto validation fails."""


class TdxWarning(UserWarning):
    """Base warning for TDXLocalKit."""


class TdxRootWarning(TdxWarning):
    """Warning emitted when an input path is automatically adjusted to a TDX root."""
