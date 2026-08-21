"""
Comprehensive pipeline integration unit tests for GeneralEngine.
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import unittest
from unittest.mock import MagicMock

from backend.engines.general.engine import GeneralEngine, EngineResponse
from backend.core.request import AIRequest

from backend.tests.fixtures.engine_fixtures import (
    create_mock_prompt_builder,
    create_mock_parser,
    create_mock_validator,
    create_mock_formatter,
)


class DummyModelRunner:
    """Mock model runner returning raw output."""
    def generate(self, prompt: str, **kwargs) -> str:
        return f"Raw LLM completion generated from: '{prompt}'"


class TestGeneralEnginePipeline(unittest.TestCase):

    def setUp(self):
        """Build an engine backed completely by controllable mock fixtures."""
        self.model_runner = DummyModelRunner()
        self.mock_prompt_builder = create_mock_prompt_builder("Mocked system instructions.")
        self.mock_parser = create_mock_parser("Mocked parsed text.")
        self.mock_validator = create_mock_validator(is_valid=True)
        self.mock_formatter = create_mock_formatter("Mocked formatted text.")

        self.engine = GeneralEngine(
            model_runner=self.model_runner,
            prompt_builder_instance=self.mock_prompt_builder,
            parser_instance=self.mock_parser,
            validator_instance=self.mock_validator,
            formatter_instance=self.mock_formatter,
        )

    def test_full_successful_pipeline_flow(self):
        """Verify that each component in the orchestration chain is called correctly."""
        request = AIRequest(question="How does offline execution work?")
        
        response = self.engine.generate(request=request)

        # 1. Assert overall pipeline state
        self.assertTrue(response.success)
        self.assertEqual(response.content, "Mocked formatted text.")

        # 2. Assert component calls
        self.mock_prompt_builder.build_prompt.assert_called_once_with(
            request=request,
            detection=None,
            engine_override=None,
        )
        self.mock_parser.parse.assert_called_once()
        self.mock_validator.validate.assert_called_once()
        self.mock_formatter.format.assert_called_once()

    def test_failed_validation_yields_unsuccessful_response(self):
        """Verify pipeline handles validation errors cleanly without raising unhandled exceptions."""
        # Swap in a failing validator mock
        self.engine.validator = create_mock_validator(
            is_valid=False,
            errors=["Code block missing closing fence."]
        )

        request = AIRequest(question="Generate code")
        response = self.engine.generate(request=request)

        self.assertFalse(response.success)
        self.assertFalse(response.is_valid)
        self.assertIn("Code block missing closing fence.", response.error)


if __name__ == "__main__":
    unittest.main()