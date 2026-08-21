"""Test runner for the Subject Detection Engine.

This script imports the detector module and runs a quick visual validation
on a set of sample academic questions.
"""

import os
import sys

# Standard Professional Practice: Ensure the parent directory is in the system path
# so the 'subjects' package can be imported reliably regardless of where you run this.
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

try:
    from subjects.detector import detect_subject
except ModuleNotFoundError:
    print("Error: Could not import 'detect_subject'.")
    print("Please ensure your folder structure has a 'subjects' folder containing 'detector.py'.")
    sys.exit(1)


# Sample test queries representing different academic subjects
TEST_CASES = [
    "What is Mathematics?",
    "Define osmosis",
    "Explain Newton's First Law",
    "What is SQL?",
    "Differentiate x²+4x",
    "What is a noun?",
    "Explain hydrocarbons"
]


def main() -> None:
    print("=" * 40)
    print("RUNNING SUBJECT DETECTION TESTS")
    print("=" * 40)
    
    for query in TEST_CASES:
        detected_class = detect_subject(query)
        print(f"Query:    '{query}'")
        print(f"Detected:  {detected_class.upper()}")
        print("-" * 40)


if __name__ == "__main__":
    main()