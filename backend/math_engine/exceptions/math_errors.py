"""
=========================================================
Africa Offline LLM Studio
Mathematics Exceptions
=========================================================
"""


class MathEngineError(Exception):
    """Base exception for the mathematics engine."""


class VerificationError(MathEngineError):
    """Raised when symbolic verification fails."""


class ParsingError(MathEngineError):
    """Raised when an expression cannot be parsed."""


class UnsupportedOperationError(MathEngineError):
    """Raised when an operation is not yet supported."""