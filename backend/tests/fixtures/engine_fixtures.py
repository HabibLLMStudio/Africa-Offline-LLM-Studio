"""
Reusable test fixtures and mocks for General Engine testing.

Author:
    Habib Aliyu Yunus
"""

from unittest.mock import MagicMock

from backend.engines.general.formatter import OutputFormatter
from backend.engines.general.parser import LLMOutputParser
from backend.engines.general.prompt_builder import PromptBuilder
from backend.engines.general.validator import OutputValidator


def create_mock_prompt_builder(
    return_prompt: str = "Standardized System Prompt",
) -> MagicMock:
    """
    Create a mock PromptBuilder.

    The build_prompt mock deliberately accepts arbitrary keyword
    arguments so it remains compatible with GeneralEngine, including
    detection and engine_override.
    """

    mock = MagicMock(spec=PromptBuilder)

    mock.build_prompt = MagicMock(
        return_value=return_prompt
    )

    return mock


def create_mock_parser(
    content: str = "Parsed response body",
) -> MagicMock:
    """
    Create a mock LLMOutputParser returning a controlled
    ParsedOutput-like object.
    """

    mock = MagicMock(spec=LLMOutputParser)

    dummy_parsed = MagicMock()

    dummy_parsed.content = content
    dummy_parsed.raw_text = content
    dummy_parsed.cleaned_text = content
    dummy_parsed.raw_output = content
    dummy_parsed.metadata = {
        "parsed_by": "MockParser"
    }

    mock.parse = MagicMock(
        return_value=dummy_parsed
    )

    return mock


def create_mock_validator(
    is_valid: bool = True,
    errors: list[str] | None = None,
) -> MagicMock:
    """
    Create a mock OutputValidator returning a controlled
    ValidationResult-like object.
    """

    mock = MagicMock(spec=OutputValidator)

    dummy_validation = MagicMock()

    dummy_validation.is_valid = is_valid
    dummy_validation.errors = (
        errors if errors is not None else []
    )

    mock.validate = MagicMock(
        return_value=dummy_validation
    )

    return mock


def create_mock_formatter(
    formatted_text: str = "Final Formatted Output",
) -> MagicMock:
    """
    Create a mock OutputFormatter returning controlled
    formatted display text.
    """

    mock = MagicMock(spec=OutputFormatter)

    mock.format = MagicMock(
        return_value=formatted_text
    )

    return mock


__all__ = [
    "create_mock_prompt_builder",
    "create_mock_parser",
    "create_mock_validator",
    "create_mock_formatter",
]
