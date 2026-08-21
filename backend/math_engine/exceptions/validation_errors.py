"""
=========================================================
Africa Offline LLM Studio
Validation Exceptions
=========================================================
"""


class ValidationError(Exception):
    """Base validation exception."""


class EmptyExpressionError(ValidationError):
    """Raised when an empty expression is supplied."""


class InvalidEquationError(ValidationError):
    """Raised when an equation is malformed."""


class MultipleVariableError(ValidationError):
    """Raised when multiple variables are detected."""


class NoVariableError(ValidationError):
    """Raised when no variable is found."""