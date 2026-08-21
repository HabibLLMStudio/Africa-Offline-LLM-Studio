"""
=========================================================
Africa Offline LLM Studio
Mathematics Engine - Full Pipeline Integration Tests

Author:
Habib Aliyu Yunus

Purpose
-------
Integration tests for the complete mathematics pipeline:

    User Question
        ↓
    Math Router
        ↓
    Intent Detection / Expression Routing
        ↓
    Specialized Solver
        ↓
    Symbolic Computation
        ↓
    Independent Verification
        ↓
    Standardized Result

These tests intentionally exercise the public math_router
interface instead of testing individual implementation
details.

Tested operations
-----------------
• Differentiation
• Integration
• Factorization
• Expansion
• Simplification
• Equation solving
• Natural-language routing
• Error handling
• Mathematical verification
=========================================================
"""

from __future__ import annotations

import pytest

from backend.math_engine.math_router import math_router


# =========================================================
# Helpers
# =========================================================


def assert_success(result: dict) -> None:
    """
    Assert that a mathematics operation completed successfully.
    """

    assert isinstance(result, dict), (
        f"Expected a dictionary result, got {type(result).__name__}"
    )

    assert result.get("status") == "success", (
        f"Expected status='success', got: {result}"
    )


def assert_verified(result: dict) -> None:
    """
    Assert that the mathematics result was independently verified.
    """

    verification = result.get("verification")

    assert isinstance(verification, dict), (
        f"Missing verification information: {result}"
    )

    assert verification.get("verified") is True, (
        f"Expected verified=True, got: {verification}"
    )


def assert_result_contains(
    result: dict,
    expected: str,
) -> None:
    """
    Assert that the returned result contains the expected
    mathematical expression.
    """

    actual = str(result.get("result", ""))

    assert actual == expected, (
        f"Expected result '{expected}', got '{actual}'"
    )


# =========================================================
# Explicit Routing Tests
# =========================================================


class TestExplicitMathRouting:
    """
    Tests for:

        math_router.route(intent, expression)
    """

    def test_differentiation_power_rule(self) -> None:
        result = math_router.route(
            "differentiate",
            "x^2",
        )

        assert_success(result)
        assert_result_contains(result, "2*x")
        assert_verified(result)

        assert result.get("intent") == "differentiate"
        assert result.get("operation") == "differentiate"
        assert result.get("solver") == "differentiation"

    def test_differentiation_chain_rule(self) -> None:
        result = math_router.route(
            "differentiate",
            "sin(x^2)",
        )

        assert_success(result)
        assert_result_contains(
            result,
            "2*x*cos(x**2)",
        )
        assert_verified(result)

        assert result.get("rule") == "CHAIN"

    def test_differentiation_product_rule(self) -> None:
        result = math_router.route(
            "differentiate",
            "x^2*sin(x)",
        )

        assert_success(result)
        assert_result_contains(
            result,
            "x*(x*cos(x) + 2*sin(x))",
        )
        assert_verified(result)

        assert result.get("rule") == "PRODUCT"

    def test_integration(self) -> None:
        result = math_router.route(
            "integrate",
            "x^2",
        )

        assert_success(result)
        assert_result_contains(
            result,
            "x**3/3",
        )
        assert_verified(result)

        assert result.get("intent") == "integrate"
        assert result.get("operation") == "integrate"
        assert result.get("solver") == "integration"

        assert result.get("answer") == "x**3/3 + C"

    def test_factorization(self) -> None:
        result = math_router.route(
            "factor",
            "x^2 - 9",
        )

        assert_success(result)
        assert_result_contains(
            result,
            "(x - 3)*(x + 3)",
        )

    def test_expansion(self) -> None:
        result = math_router.route(
            "expand",
            "(x + 2)(x + 3)",
        )

        assert_success(result)
        assert_result_contains(
            result,
            "x**2 + 5*x + 6",
        )

    def test_simplification(self) -> None:
        result = math_router.route(
            "simplify",
            "3x + 5x - 2",
        )

        assert_success(result)
        assert_result_contains(
            result,
            "8*x - 2",
        )

    def test_equation_solving(self) -> None:
        result = math_router.route(
            "solve",
            "2x + 5 = 15",
        )

        assert_success(result)

        answer = str(result.get("answer", ""))
        result_text = str(result.get("result", ""))

        assert (
            answer == "x = 5"
            or result_text == "5"
            or "x = 5" in answer
        ), f"Unexpected equation-solving result: {result}"


# =========================================================
# Natural-Language Routing Tests
# =========================================================


class TestNaturalLanguageMathRouting:
    """
    Tests for the public user-facing route_query() interface.
    """

    def test_route_query_differentiation(self) -> None:
        result = math_router.route_query(
            "differentiate x^2"
        )

        assert_success(result)
        assert_result_contains(result, "2*x")
        assert_verified(result)

    def test_route_query_derivative_request(self) -> None:
        result = math_router.route_query(
            "find the derivative of sin(x^2)"
        )

        assert_success(result)
        assert_result_contains(
            result,
            "2*x*cos(x**2)",
        )
        assert_verified(result)

    def test_route_query_integration(self) -> None:
        result = math_router.route_query(
            "integrate x^2"
        )

        assert_success(result)
        assert_result_contains(
            result,
            "x**3/3",
        )
        assert_verified(result)

    def test_route_query_integral_request(self) -> None:
        result = math_router.route_query(
            "find the integral of cos(x)"
        )

        assert_success(result)
        assert_result_contains(
            result,
            "sin(x)",
        )
        assert_verified(result)

    def test_route_query_factorization(self) -> None:
        result = math_router.route_query(
            "factor x^2 - 9"
        )

        assert_success(result)
        assert_result_contains(
            result,
            "(x - 3)*(x + 3)",
        )

    def test_route_query_expansion(self) -> None:
        result = math_router.route_query(
            "expand (x + 2)(x + 3)"
        )

        assert_success(result)
        assert_result_contains(
            result,
            "x**2 + 5*x + 6",
        )

    def test_route_query_simplification(self) -> None:
        result = math_router.route_query(
            "simplify 3x + 5x - 2"
        )

        assert_success(result)
        assert_result_contains(
            result,
            "8*x - 2",
        )

    def test_route_query_equation_solving(self) -> None:
        result = math_router.route_query(
            "solve 2x + 5 = 15"
        )

        assert_success(result)

        answer = str(result.get("answer", ""))
        result_text = str(result.get("result", ""))

        assert (
            answer == "x = 5"
            or result_text == "5"
            or "x = 5" in answer
        ), f"Unexpected equation-solving result: {result}"


# =========================================================
# Verification Tests
# =========================================================


class TestMathematicalVerification:
    """
    Ensure successful symbolic calculations are verified.
    """

    @pytest.mark.parametrize(
        ("intent", "expression"),
        [
            ("differentiate", "x^2"),
            ("differentiate", "sin(x^2)"),
            ("differentiate", "x^2*sin(x)"),
            ("integrate", "x^2"),
            ("integrate", "sin(x)"),
        ],
    )
    def test_symbolic_verification(
        self,
        intent: str,
        expression: str,
    ) -> None:
        result = math_router.route(
            intent,
            expression,
        )

        assert_success(result)
        assert_verified(result)


# =========================================================
# Error Handling Tests
# =========================================================


class TestMathPipelineErrorHandling:
    """
    The mathematics pipeline must fail safely.

    Invalid input should produce a controlled response
    rather than an uncaught Python exception.
    """

    @pytest.mark.parametrize(
        "question",
        [
            "",
            "differentiate",
            "integrate",
            "factor",
            "expand",
            "simplify",
            "solve",
        ],
    )
    def test_invalid_natural_language_input(
        self,
        question: str,
    ) -> None:
        try:
            result = math_router.route_query(question)
        except Exception as exc:
            pytest.fail(
                f"route_query() raised an unexpected exception "
                f"for {question!r}: {exc}"
            )

        assert isinstance(result, dict), (
            f"Expected controlled dictionary response, got: "
            f"{type(result).__name__}"
        )

        assert result.get("status") in {
            "error",
            "success",
        }

    @pytest.mark.parametrize(
        ("intent", "expression"),
        [
            ("differentiate", ""),
            ("integrate", ""),
            ("factor", ""),
            ("expand", ""),
            ("simplify", ""),
            ("solve", ""),
        ],
    )
    def test_invalid_explicit_input(
        self,
        intent: str,
        expression: str,
    ) -> None:
        try:
            result = math_router.route(
                intent,
                expression,
            )
        except Exception as exc:
            pytest.fail(
                f"route() raised an unexpected exception "
                f"for intent={intent!r}, "
                f"expression={expression!r}: {exc}"
            )

        assert isinstance(result, dict), (
            f"Expected controlled dictionary response, got: "
            f"{type(result).__name__}"
        )


# =========================================================
# End-to-End Pipeline Smoke Test
# =========================================================


class TestFullMathPipeline:
    """
    High-level smoke test covering multiple operations through
    the public router interfaces.
    """

    def test_complete_math_pipeline(self) -> None:
        questions = [
            (
                "differentiate x^2",
                "2*x",
            ),
            (
                "find the derivative of sin(x^2)",
                "2*x*cos(x**2)",
            ),
            (
                "integrate x^2",
                "x**3/3",
            ),
            (
                "factor x^2 - 9",
                "(x - 3)*(x + 3)",
            ),
            (
                "expand (x + 2)(x + 3)",
                "x**2 + 5*x + 6",
            ),
            (
                "simplify 3x + 5x - 2",
                "8*x - 2",
            ),
        ]

        for question, expected in questions:
            result = math_router.route_query(question)

            assert_success(result)

            actual = str(result.get("result", ""))

            assert actual == expected, (
                f"\nQuestion: {question}"
                f"\nExpected: {expected}"
                f"\nActual:   {actual}"
                f"\nResponse: {result}"
            )


# =========================================================
# Script Entry Point
# =========================================================


if __name__ == "__main__":
    pytest.main(
        [
            __file__,
            "-v",
        ]
    )