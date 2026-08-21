"""
Test Calculus & Matrix Capabilities
"""

import json
from math_engine.solver import math_solver


def test_calculus_and_matrices():
    print("🚀 Testing Calculus and Matrix Capabilities...\n")

    # Test 1: Polynomial Derivative
    d1 = "d/dx(x^3 + 2x^2 - 5x + 7)"
    print(f"1. Derivative: {d1}")
    print(json.dumps(math_solver.solve_derivative(d1), indent=2))
    print("-" * 50)

    # Test 2: Product Rule Derivative
    d2 = "derivative of x^2 * sin(x) with respect to x"
    print(f"2. Product Rule Derivative: {d2}")
    print(json.dumps(math_solver.solve_derivative(d2), indent=2))
    print("-" * 50)

    # Test 3: 2x2 Matrix Determinant
    m1 = "det([[1, 2], [3, 4]])"
    print(f"3. 2x2 Determinant: {m1}")
    print(json.dumps(math_solver.solve_matrix_det(m1), indent=2))
    print("-" * 50)

    # Test 4: 3x3 Matrix Determinant
    m2 = "determinant of [[2, 0, 1], [3, 0, 0], [5, 1, 1]]"
    print(f"4. 3x3 Determinant: {m2}")
    print(json.dumps(math_solver.solve_matrix_det(m2), indent=2))


if __name__ == "__main__":
    test_calculus_and_matrices()