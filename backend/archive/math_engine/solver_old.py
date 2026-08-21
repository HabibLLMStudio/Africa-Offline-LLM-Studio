"""
==========================================================
Local LLM Studio
SymPy Mathematics Engine

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026
==========================================================
"""

from math_engine.formatter import formatter
from sympy import symbols, Eq, solve
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)


class MathSolver:
    """
    Offline symbolic mathematics engine powered by SymPy.
    Handles algebraic equation parsing, implicit multiplication, and JSON safety.
    """

    def __init__(self):
        # Enables natural math parsing (e.g., converts '2x' into '2*x' automatically)
        self.transformations = standard_transformations + (
            implicit_multiplication_application,
        )

    def solve_linear_equation(self, expression: str) -> dict:
        """
        Solves algebraic equations in natural format.

        Supported Inputs:
            - "2x + 4 = 10"
            - "3y - 5 = 2y + 10"
            - "1/2*a + 4 = 12"

        from math_engine.formatter import formatter

result = sp.diff(expr, x)

steps = [
    "Recognize the function.",
    "Apply the power rule.",
    "Differentiate every term.",
]

return formatter.format_result(
    problem=expression,
    objective="Differentiate the function.",
    steps=steps,
    answer=result,
    explanation="The derivative gives the rate of change of the function.",
    exam_tip="Differentiate each term separately using the power rule."
)
            parts = expression.split("=")
            if len(parts) != 2:
                return {
                    "success": False,
                    "error": "Equation must contain exactly one '=' sign.",
                }

            left_str, right_str = parts[0].strip(), parts[1].strip()

            # 2. Parse expressions with implicit multiplication support
            left_expr = parse_expr(left_str, transformations=self.transformations)
            right_expr = parse_expr(right_str, transformations=self.transformations)

            equation = Eq(left_expr, right_expr)

            # 3. Dynamically discover the unknown variable (x, y, z, etc.)
            free_symbols = list(equation.free_symbols)
            if not free_symbols:
                # Edge case: "4 = 4" or "4 = 10"
                target_symbol = symbols("x")
            else:
                # Solve for the first detected variable
                target_symbol = free_symbols[0]

            raw_solution = solve(equation, target_symbol)

            # 4. Convert SymPy types to strings for 100% safe JSON API responses
            formatted_solution = [str(sol) for sol in raw_solution]

            return {
                "success": True,
                "target_variable": str(target_symbol),
                "solution": formatted_solution,
            }

        except Exception as e:
            return {
                "success": False,
                "error": f"Math Engine Parsing Error: {str(e)}",
            }


# Module instance
math_solver = MathSolver()

def solve_statistics(self, question):

    return {
        "success": False,
        "message": "Statistics engine coming soon."
    }


def graph(self, question):

    return {
        "success": False,
        "message": "Graph engine coming soon."
    }