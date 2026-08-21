"""
=========================================================
Africa Offline LLM Studio
Calculus Engine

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


class CalculusEngine:

    def __init__(self):

        self.transformations = (
            standard_transformations
            + (implicit_multiplication_application,)
        )

    ##################################################
    # DIFFERENTIATION
    ##################################################

    def differentiate(self, question):

        try:

            question = question.replace("y=", "").replace("f(x)=", "")

            x = sp.Symbol("x")

            expr = parse_expr(
                question,
                transformations=self.transformations,
            )

            result = sp.diff(expr, x)

            steps = [

                "Identify the function.",

                "Apply the differentiation rules.",

                "Differentiate every term with respect to x.",

            ]

            return formatter.format_result(

                problem=question,

                objective="Differentiate the function.",

                steps=steps,

                answer=result,

                explanation="Differentiation measures the rate of change of a function.",

                exam_tip="Differentiate one term at a time using the power rule.",

            )

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }

    ##################################################
    # INTEGRATION
    ##################################################

    def integrate(self, question):

        try:

            x = sp.Symbol("x")

            expr = parse_expr(

                question,

                transformations=self.transformations,

            )

            result = sp.integrate(expr, x)

            steps = [

                "Identify the expression.",

                "Apply integration rules.",

                "Add the constant of integration C.",

            ]

            answer = f"{result} + C"

            return formatter.format_result(

                problem=question,

                objective="Evaluate the integral.",

                steps=steps,

                answer=answer,

                explanation="Integration is the reverse process of differentiation.",

                exam_tip="Always remember the constant of integration.",

            )

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }