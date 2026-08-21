"""
============================================================
Africa Offline LLM Studio
Unit Tests: Central AI Orchestrator
============================================================

Module:
    tests/test_orchestrator.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Isolated unit testing for orchestrator request validation,
    route detection, specialized model resolution, and fallbacks.
============================================================
"""

from unittest.mock import MagicMock, patch
import pytest
from backend.core.orchestrator import Orchestrator


@pytest.fixture
def mock_llm():
    """Provides a mocked local LLM connector for isolated orchestrator tests."""
    llm = MagicMock()
    llm.generate.return_value = {
        "status": "success",
        "response": "def calculate(): pass"
    }
    return llm


def test_empty_message_validation():
    """Verifies that empty or whitespace-only messages return a structured error."""
    orch = Orchestrator()
    result = orch.process("")
    assert result["status"] == "error"
    assert "Please enter a message." in result["response"]


def test_programming_route_model_auto_resolution(mock_llm):
    """Verifies programming queries automatically map to qwen2.5-coder:1.5b."""
    orch = Orchestrator(llm=mock_llm)
    
    with patch("backend.core.orchestrator.detect_route", return_value="programming"), \
         patch("backend.core.orchestrator.process_programming_query") as mock_prog:
        
        mock_prog.return_value = {
            "status": "ready_for_llm",
            "formatted_prompt": "System: Write python code",
            "language": "python",
            "operation": "generate",
            "handler": "programming_generate_handler"
        }

        result = orch.process("Write a calculator in Python")
        
        assert result["status"] == "success"
        assert result["model"] == "qwen2.5-coder:1.5b"
        assert result["programming"]["is_programming"] is True


def test_explicit_model_override(mock_llm):
    """Verifies that explicitly passed model flags take priority over route mappings."""
    orch = Orchestrator(llm=mock_llm)
    
    with patch("backend.core.orchestrator.detect_route", return_value="programming"), \
         patch("backend.core.orchestrator.process_programming_query") as mock_prog:
        
        mock_prog.return_value = {
            "status": "ready_for_llm",
            "formatted_prompt": "System: Write python code"
        }

        result = orch.process("Write a calculator", model="tinyllama:latest")
        
        assert result["model"] == "tinyllama:latest"


def test_math_route_model_auto_resolution(mock_llm):
    """Verifies math queries automatically map to qwen2-math:1.5b."""
    orch = Orchestrator(llm=mock_llm)
    
    with patch("backend.core.orchestrator.detect_route", return_value="math"):
        result = orch.process("Solve 2x + 5 = 15")
        
        assert result["status"] == "success"
        assert result["model"] == "qwen2-math:1.5b"
        assert result["route"] == "math"


def test_general_route_fallback(mock_llm):
    """Verifies unclassified/general queries fall back to llama3.2:1b."""
    orch = Orchestrator(llm=mock_llm)
    
    with patch("backend.core.orchestrator.detect_route", return_value="general"):
        result = orch.process("What is the capital of Nigeria?")
        
        assert result["status"] == "success"
        assert result["model"] == "llama3.2:1b"
        assert result["route"] == "general"