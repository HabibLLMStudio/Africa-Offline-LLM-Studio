"""
=========================================================
Africa Offline LLM Studio
Deterministic Equation Solver Engine (SymPy CAS)
Path: backend/math_engine/equation_solver.py

Author: Habib Aliyu Yunus
Description: Parses linear and algebraic equations, solves them
             symbolically using SymPy, and builds a MathResult standard V1.0 payload.
=========================================================
"""

import logging
from typing import List, Optional
from sympy import parse_expr, Eq, solve, Symbol, latex, simplify

from math_engine.result_schema import MathResult, Verification
from math_engine.step_generators.equation_steps import equation_step_generator

logger = logging.getLogger("EquationSolver")


class EquationSolver:
    """Deterministic Computer Algebra System (CAS) solver using SymPy."""

    def solve(self, expression_str: str) -> Optional[MathResult]:
        """
        Solves an equation string (e.g., '5x - 8 = 17') deterministically.
        
        :param expression_str: The raw math equation prompt from user.
        :return: Populated MathResult schema, or None if parsing fails.
        """
        try:
            # 1. Clean and split LHS / RHS around '='
            clean_str = expression_str.replace(" ", "").replace("^", "**")
            if "=" not in clean_str:
                return None

            lhs_str, rhs_str = clean_str.split("=")
            
            # 2. SymPy Symbolic Parsing
            lhs_expr = parse_expr(lhs_str)
            rhs_expr = parse_expr(rhs_str)
            
            # Detect variables in expression
            free_symbols = list(lhs_expr.free_symbols.union(rhs_expr.free_symbols))
            if not free_symbols:
                return None
            
            # Sort symbols to select target variable deterministically (e.g., 'x')
            target_var = sorted(free_symbols, key=lambda s: s.name)[0]

            # 3. Symbolic Solution
            sympy_eq = Eq(lhs_expr, rhs_expr)
            solutions = solve(sympy_eq, target_var)
            
            if not solutions:
                return None

            primary_solution = solutions[0]
            answer_str = f"{target_var.name} = {latex(primary_solution)}"

            # 4. Generate Deterministic Derivation Steps
            steps = equation_step_generator.generate(
                lhs=lhs_expr,
                rhs=rhs_expr,
                target_var=target_var,
                solutions=solutions
            )

            # 5. Symbolic Verification (LHS = RHS substitution check)
            lhs_val = lhs_expr.subs(target_var, primary_solution)
            rhs_val = rhs_expr.subs(target_var, primary_solution)
            is_verified = bool(simplify(lhs_val - rhs_val) == 0)

            verification_payload = Verification(
                verified=is_verified,
                details=f"${target_var.name} = {latex(primary_solution)}$ into original equation.",
                lhs=latex(lhs_val),
                rhs=latex(rhs_val)
            )

            # 6. Build Standard V1.0 MathResult Payload
            result = MathResult(
                status="success",
                topic="Linear Equation",
                problem=f"{latex(lhs_expr)} = {latex(rhs_expr)}",
                objective=f"Solve for {target_var.name}.",
                given=[
                    f"Equation: ${latex(lhs_expr)} = {latex(rhs_expr)}$",
                    f"Target Variable: ${target_var.name}$"
                ],
                principle="A linear equation is solved by isolating the target variable using inverse operations while preserving equality.",
                steps=steps,
                answer=answer_str,
                verification=verification_payload,
                concept="Linear equations are solved by applying inverse operations equally to both sides until the variable is isolated.",
                common_mistakes=[
                    "Incorrect transposition of terms across the equals sign.",
                    "Dividing or multiplying only one side of the equation.",
                    "Arithmetic and sign errors during simplification."
                ],
                exam_tip="Apply the exact same operation to both sides of the equation at every step to maintain mathematical equality.",
                difficulty="Junior Secondary",
                curriculum_mapping=["WAEC", "NECO", "BECE", "JAMB"],
                estimated_time="2 minutes",
                confidence="100%"
            )

            return result

        except Exception as err:
            logger.error(f"Failed to solve equation '{expression_str}': {err}", exc_info=True)
            return None


# Singleton instance exported for math_router.py
equation_solver = EquationSolver()