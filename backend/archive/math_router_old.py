"""
=========================================================
Africa Offline LLM Studio
Module: Core Deterministic Math Engine Router
Path: backend/math_engine/math_router.py

Author: Habib Aliyu Yunus
Description: Automatically detects mathematical intent and dispatches
             queries to SymPy / CAS specialized solvers (e.g., SimplifySolver).
=========================================================
"""

from __future__ import annotations

import logging
import time
from typing import Any, Dict, Optional, Set

logger = logging.getLogger("MathRouter")

# Step 1: Allowed deterministic CAS math intents set update
MATH_INTENTS: Set[str] = {
    "solve",
    "simplify",
    "differentiate",
    "integrate",
    "matrix",
    "statistics",
    "graph",
    "calculus",
    "geometry",
    "probability",
    "arithmetic",
}


class MathRouter:
    """Core Deterministic Math Engine Router.

    Routes incoming natural language math queries to SymPy / CAS modules
    and returns formatted structured solutions.
    """

    def __init__(self) -> None:
        pass

    # ---------------------------------------------------------
    # Backward Compatibility
    # ---------------------------------------------------------
    def process(self, question: str) -> Dict[str, Any]:
        """Legacy wrapper used by ChatService."""
        return self.route_query(question)

    # ---------------------------------------------------------
    # Detect + Route Automatically
    # ---------------------------------------------------------
    def route_query(self, question: str) -> Dict[str, Any]:
        """Automatically detect mathematical intent and dispatch to the appropriate
        solver.
        """
        start_time = time.perf_counter()

        # Dynamic import fallback for Intent Detector
        try:
            from math_engine.intent_detector import detector
        except ImportError:
            try:
                from backend.math_engine.intent_detector import detector
            except ImportError:
                from intent_detector import detector

        detected_intent = detector.detect(question)

        # Step 2: Debug Banner immediately after intent detection
        print("\n")
        print("=" * 80)
        print("MATH ROUTER")
        print(f"QUESTION : {question}")
        print(f"INTENT   : {detected_intent}")
        print("=" * 80)
        print("\n")

        # Normalize intent (extract string if object returned)
        if hasattr(detected_intent, "category"):
            intent_str = getattr(detected_intent, "category", "general")
        elif isinstance(detected_intent, str):
            intent_str = detected_intent.lower()
        else:
            intent_str = "general"

        result = self.route(intent_str, question)

        # Track total execution time in milliseconds
        execution_time_ms = round((time.perf_counter() - start_time) * 1000, 2)
        result["execution_time_ms"] = execution_time_ms

        return result

    def route(self, intent: str, question: str) -> Dict[str, Any]:
        """Dispatches the query based on detected intent to specialized solvers
        or yields to Ollama.
        """
        logger.info("=" * 60)
        logger.info(f"QUESTION : {question}")
        logger.info(f"INTENT   : {intent}")
        logger.info("=" * 60)

        # Step 1 Check: Yield to Ollama LLM if intent is not in MATH_INTENTS
        if intent not in MATH_INTENTS:
            logger.info(
                f"'{question}' classified as '{intent}'. Forwarding to LLM."
            )
            return {
                "handled_by_sympy": False,
                "is_math": False,
                "solution": None,
                "answer": None,
            }

        try:
            solver_response = self._dispatch_to_solver(intent, question)

            # If solver succeeded, enrich with standard engine metadata
            if solver_response.get("status") == "success":
                solution_text = solver_response.get("result") or solver_response.get("answer")

                return {
                    "status": "success",
                    "handled_by_sympy": True,
                    "is_math": True,
                    "intent": intent,
                    "question": question,
                    "problem": solver_response.get("problem", question),
                    "operation": solver_response.get("operation", intent),
                    "expression": solver_response.get("expression", question),
                    "answer": solver_response.get("answer", solution_text),
                    "result": solution_text,
                    "solution": solution_text,
                    "latex": solver_response.get("latex", ""),
                    "engine": "Africa Offline Mathematics Engine",
                    "powered_by": "SymPy CAS",
                }

            # Solver error fallback
            return solver_response

        except Exception as e:
            logger.error(
                f"MathRouter evaluation error for '{question}': {e}",
                exc_info=True,
            )
            return {
                "status": "error",
                "handled_by_sympy": False,
                "is_math": False,
                "error": str(e),
                "solution": None,
                "answer": None,
            }

    def _dispatch_to_solver(self, intent: str, question: str) -> Dict[str, Any]:
        """Dispatches the mathematical problem to the specific engine module."""
        # Simplify & Basic Arithmetic Solver Engine
        if intent in ("simplify", "arithmetic"):
            try:
                from math_engine.simplify_solver import simplify_solver
            except ImportError:
                try:
                    from backend.math_engine.simplify_solver import simplify_solver
                except ImportError:
                    from simplify_solver import simplify_solver

            return simplify_solver.solve(question)

        # Equation Solver Engine
        elif intent == "solve":
            try:
                from math_engine.equation_solver import equation_solver
                return equation_solver.solve(question)
            except ImportError:
                try:
                    from math_engine.simplify_solver import simplify_solver
                    return simplify_solver.solve(question)
                except ImportError:
                    from simplify_solver import simplify_solver
                    return simplify_solver.solve(question)

        # Default fallback for unhandled math solvers
        else:
            try:
                from math_engine.simplify_solver import simplify_solver
                return simplify_solver.solve(question)
            except ImportError:
                from simplify_solver import simplify_solver
                return simplify_solver.solve(question)


# Singleton Instance Export
math_router = MathRouter()


# ---------------------------------------------------------
# Global Compatibility Function
# ---------------------------------------------------------
def process_math_query(question: str) -> Dict[str, Any]:
    """Global functional wrapper for direct module-level imports.

    Usage: from math_engine.math_router import process_math_query
    """
    # Step 3: Print entry point message
    print("process_math_query() CALLED")
    return math_router.route_query(question)


# ---------------------------------------------------------
# Local Diagnostic Execution
# ---------------------------------------------------------
if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO, format="%(message)s")

    test_queries = [
        "1+1",
        "2x+3x",
        "expand (x+2)^2",
        "factor x^2+5x+6",
        "What is the capital of Nigeria?",
    ]

    print("\n==============================")
print("RAW INTENT:", detected_intent)
print("TYPE:", type(detected_intent))

if hasattr(detected_intent, "category"):
    print("CATEGORY:", detected_intent.category)

print("==============================\n")