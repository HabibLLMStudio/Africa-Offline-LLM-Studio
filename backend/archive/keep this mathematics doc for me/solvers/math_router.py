"""
=========================================================
Local LLM Studio - Modular Math Router Engine
Offline AI Workspace

Author: Habib Aliyu Yunus
=========================================================
"""

import logging
from typing import Any, Callable, Dict, Optional

# Flexible modular solver imports with dual path support
try:
    from math_engine.solvers.equation_solver import equation_solver
except ImportError:
    try:
        from backend.math_engine.solvers.equation_solver import equation_solver
    except ImportError:
        equation_solver = None

try:
    from math_engine.solvers.simplify_solver import simplify_solver
except ImportError:
    try:
        from backend.math_engine.solvers.simplify_solver import simplify_solver
    except ImportError:
        simplify_solver = None

try:
    from math_engine.solvers.differentiation_solver import differentiation_solver
except ImportError:
    try:
        from backend.math_engine.solvers.differentiation_solver import differentiation_solver
    except ImportError:
        differentiation_solver = None

try:
    from math_engine.solvers.integration_solver import integration_solver
except ImportError:
    try:
        from backend.math_engine.solvers.integration_solver import integration_solver
    except ImportError:
        integration_solver = None

# Intent detector import with dual path support
try:
    from math_engine.intent_detector import detector
except ImportError:
    try:
        from backend.math_engine.intent_detector import detector
    except ImportError:
        detector = None


logger = logging.getLogger("LocalLLMStudio.MathRouter")


class MathRouter:
    """
    Routes extracted mathematical queries to their specialized domain solvers
    based on the classified intent.
    """

    def __init__(self):
        self._dispatch_map: Dict[str, Optional[Callable[..., Dict[str, Any]]]] = {}
        self.refresh_dispatch_table()

    def refresh_dispatch_table(self) -> None:
        """Binds detected intent keys directly to modular solver instances."""
        self._dispatch_map = {
            "solve": equation_solver.solve if equation_solver else None,
            "simplify": simplify_solver.solve if simplify_solver else None,
            "differentiate": differentiation_solver.solve if differentiation_solver else None,
            "integrate": integration_solver.solve if integration_solver else None,
            "matrix": None,
            "statistics": None,
            "geometry": None,
            "probability": None,
            "trigonometry": None,
        }

        active_routes = {
            k: v.__qualname__ if v else None for k, v in self._dispatch_map.items()
        }
        logger.info(f"MathRouter Dispatch Table initialized: {active_routes}")

    def route(self, intent: str, expression: str, **kwargs) -> Dict[str, Any]:
        """
        Routes the expression to the corresponding domain solver.
        """
        if not expression or not str(expression).strip():
            return {
                "status": "error",
                "handled_by_sympy": False,
                "message": "Empty expression received by MathRouter.",
            }

        handler = self._dispatch_map.get(intent)

        if handler is None:
            logger.warning(
                f"No active solver registered for intent '{intent}'. Falling back to LLM."
            )
            return {
                "status": "fallback_to_llm",
                "handled_by_sympy": False,
                "intent": intent,
                "cleaned_query": expression,
                "message": f"No active module found for math intent '{intent}'.",
            }

        try:
            logger.info(f"Routing expression '{expression}' under intent '{intent}'")
            result = handler(expression, **kwargs)

            if isinstance(result, dict):
                return result

            return {
                "status": "success",
                "handled_by_sympy": True,
                "solution": str(result),
                "raw_result": str(result),
            }

        except Exception as e:
            logger.error(
                f"Execution error in solver for intent '{intent}': {e}", exc_info=True
            )
            return {
                "status": "error",
                "handled_by_sympy": False,
                "intent": intent,
                "message": f"Solver execution failed: {str(e)}",
            }


# Singleton instance
math_router = MathRouter()


def process_math_query(question: str, **kwargs) -> Dict[str, Any]:
    print("\n************")
    print("MATH ROUTER CALLED")
    print("Question:", question)
    print("************\n")
    """
    Top-level helper function for chat_service.py to detect intent and route math queries.
    """
    intent = "simplify"
    target_expression = question

    if detector:
        try:
            detection_result = detector.detect(question)
            if isinstance(detection_result, dict):
                intent = detection_result.get("intent", "simplify")
                target_expression = detection_result.get("expression", question)
            elif isinstance(detection_result, str):
                intent = detection_result
        except Exception as err:
            logger.warning(f"Intent detection failed, falling back to 'simplify': {err}")

    logger.info(f"Detected Intent: '{intent}' | Expression: '{target_expression}'")

    print("\n========== DETECTION ==========")
    print("Intent:", intent)
    print("Expression:", target_expression)
    print("Dispatch keys:", math_router._dispatch_map.keys())
    print("Selected handler:", math_router._dispatch_map.get(intent))
    print("===============================\n")

    return math_router.route(
        intent=intent,
        expression=target_expression,
        **kwargs
    )