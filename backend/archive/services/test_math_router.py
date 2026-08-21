"""
==========================================================
Local LLM Studio — Math Router Pipeline Test Harness

Author: Habib Aliyu Yunus
Description: Automated evaluation suite for testing prompt intent
             classification and symbolic math execution.
==========================================================
"""

import json
from math_router import math_router


def run_pipeline_tests() -> None:
    """
    Executes intent classification and solver routing against
    a benchmark set of math and natural language prompts.
    """
    test_questions = [
        "2x+4=10",
        "solve 3y-5=16",
        "Explain mean deviation",
        "Who is Albert Einstein?",
        "In 2026 I built 3 local LLM models",  # Edge case test
    ]

    print("🚀 Starting Local LLM Studio Math Engine Benchmark\n" + "=" * 60)

    for idx, question in enumerate(test_questions, start=1):
        print(f"\n[Test #{idx}] Prompt: \"{question}\"")

        is_math = math_router.is_math_question(question)
        print(f" ├─ Identified as Math: {is_math}")

        if is_math:
            # Route through the unified solver pipeline
            execution_result = math_router.route_and_solve(question)
            print(" └─ Engine Execution Result:")
            print(json.dumps(execution_result, indent=4))
        else:
            print(" └─ Action: Passed directly to primary LLM Chat pipeline.")

    print("\n" + "=" * 60)
    print("✅ Benchmark execution finished cleanly.")


if __name__ == "__main__":
    run_pipeline_tests()