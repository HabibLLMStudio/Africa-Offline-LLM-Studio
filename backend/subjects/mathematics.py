"""
=========================================================
Africa Offline LLM Studio
Mathematics Subject Module

Author:
Habib Aliyu Yunus
=========================================================
"""

from services.math_router import process_math_query


def solve(question: str):
    """
    Process a mathematics question using the SymPy engine.

    Returns:
        - Formatted SymPy result if handled.
        - None if the question is not recognised.
    """

    try:
        result = process_math_query(question)

        if result is not None:
            return result

    except Exception as e:
        print(f"[Mathematics Module] Error: {e}")

    return None