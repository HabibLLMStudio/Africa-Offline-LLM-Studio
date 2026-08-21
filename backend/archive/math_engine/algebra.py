"""
=========================================================
Africa Offline LLM Studio
Algebra Engine

Author:
Habib Aliyu Yunus
=========================================================
"""

import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)

from math_engine.formatter import formatter


class AlgebraEngine:

    def __init__(self):

        self.transformations = (
            standard_transformations
            + (implicit_multiplication_application,)
        )

    ###################################################
    # Solve Equation
    ###################################################

    def solve(self, question):

        try:

            if "=" not in question:

                return self.simplify(question)

            left, right = question.split("=")

            left = parse_expr(
                left,
                transformations=self.transformations,
            )

            right = parse_expr(
                right,
                transformations=self.transformations,
            )

            variable = list((left - right).free_symbols)[0]

            equation = sp.Eq(left, right)

            answer = sp.solve(equation, variable)

            steps = [

                "Move all variable terms to one side.",

                "Simplify both sides.",

                f"Solve for {variable}.",

            ]

            return formatter.format_result(

                problem=question,

                objective="Solve the equation.",

                steps=steps,

                answer=answer,

                explanation="The unknown variable is isolated using symbolic algebra.",

                exam_tip="Always simplify before solving.",

            )

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }

    ###################################################
    # Simplify Expression
    ###################################################

    def simplify(self, question):

        try:

            expr = parse_expr(

                question,

                transformations=self.transformations,

            )

            result = sp.simplify(expr)

            steps = [

                "Parse the mathematical expression.",

                "Apply symbolic simplification.",

            ]

            return formatter.format_result(

                problem=question,

                objective="Simplify the mathematical expression.",

                steps=steps,

                answer=result,

                explanation="SymPy simplifies the expression exactly.",

                exam_tip="Always simplify brackets before collecting like terms.",

            )

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }