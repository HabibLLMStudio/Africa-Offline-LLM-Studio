"""
=========================================================
Africa Offline LLM Studio
Differentiation Rule Detector

Author:
Habib Aliyu Yunus

Purpose
-------
Detect the primary differentiation rule required for a
SymPy expression.

The detector does not perform differentiation.

It identifies the mathematical structure so that the
DifferentiationSolver can generate an appropriate
educational explanation.

Supported Rules
---------------
- CONSTANT
- POWER
- SUM
- PRODUCT
- QUOTIENT
- SINE
- COSINE
- TANGENT
- EXPONENTIAL
- LOGARITHMIC
- CHAIN
- GENERAL
=========================================================
"""

from __future__ import annotations

from enum import Enum, auto

import sympy as sp


class DifferentiationRule(Enum):
    """
    Supported differentiation rules.
    """

    CONSTANT = auto()
    POWER = auto()
    SUM = auto()
    PRODUCT = auto()
    QUOTIENT = auto()

    SINE = auto()
    COSINE = auto()
    TANGENT = auto()

    EXPONENTIAL = auto()
    LOGARITHMIC = auto()

    CHAIN = auto()
    GENERAL = auto()


class DifferentiationRuleDetector:
    """
    Detect the dominant differentiation rule of a
    SymPy expression.
    """

    def detect(
        self,
        expression: sp.Expr,
    ) -> DifferentiationRule:
        """
        Detect the primary differentiation rule.
        """

        if not isinstance(expression, sp.Expr):
            raise TypeError(
                "expression must be a SymPy expression."
            )

        if expression.is_number:
            return DifferentiationRule.CONSTANT

        if expression.is_Symbol:
            return DifferentiationRule.POWER

        if expression.is_Add:
            return DifferentiationRule.SUM

        if self._is_quotient(expression):
            return DifferentiationRule.QUOTIENT

        if expression.is_Mul:
            return DifferentiationRule.PRODUCT

        if expression.func == sp.sin:
            return self._function_rule(
                expression,
                DifferentiationRule.SINE,
            )

        if expression.func == sp.cos:
            return self._function_rule(
                expression,
                DifferentiationRule.COSINE,
            )

        if expression.func == sp.tan:
            return self._function_rule(
                expression,
                DifferentiationRule.TANGENT,
            )

        if expression.func == sp.exp:
            return self._function_rule(
                expression,
                DifferentiationRule.EXPONENTIAL,
            )

        if expression.func == sp.log:
            return self._function_rule(
                expression,
                DifferentiationRule.LOGARITHMIC,
            )

        if expression.is_Pow:
            return self._power_rule(expression)

        return DifferentiationRule.GENERAL

    # --------------------------------------------------
    # Function Rules
    # --------------------------------------------------

    @staticmethod
    def _function_rule(
        expression: sp.Expr,
        direct_rule: DifferentiationRule,
    ) -> DifferentiationRule:

        if not expression.args:
            return direct_rule

        argument = expression.args[0]

        if argument.is_number:
            return direct_rule

        if argument.is_Symbol:
            return direct_rule

        return DifferentiationRule.CHAIN

    # --------------------------------------------------
    # Power Rule
    # --------------------------------------------------

    @staticmethod
    def _power_rule(
        expression: sp.Expr,
    ) -> DifferentiationRule:

        base = expression.base

        if base.is_number:
            return DifferentiationRule.CONSTANT

        if base.is_Symbol:
            return DifferentiationRule.POWER

        return DifferentiationRule.CHAIN

    # --------------------------------------------------
    # Quotient Rule
    # --------------------------------------------------

    @staticmethod
    def _is_quotient(
        expression: sp.Expr,
    ) -> bool:

        if not expression.is_Mul:
            return False

        negative_powers = [
            factor
            for factor in expression.args
            if (
                factor.is_Pow
                and factor.exp.is_negative
            )
        ]

        return bool(negative_powers)


differentiation_rule_detector = (
    DifferentiationRuleDetector()
)


__all__ = [
    "DifferentiationRule",
    "DifferentiationRuleDetector",
    "differentiation_rule_detector",
]