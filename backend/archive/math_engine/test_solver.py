"""
==========================================================
Local LLM Studio - Solver Test Script
==========================================================
"""
import json
from solver import math_solver

def main():
    """
    Main execution function to test the MathSolver capabilities.
    """
    print("Initializing Local LLM Studio Math Engine Tests...\n")

    # Test 1: Standard input (using the new implicit multiplication feature!)
    equation_1 = "2x + 4 = 10"
    print(f"Testing Equation: {equation_1}")
    result_1 = math_solver.solve_linear_equation(equation_1)
    
    # Using json.dumps makes the console output much easier to read
    print(json.dumps(result_1, indent=4))
    print("-" * 40)

    # Test 2: Different variable and spacing
    equation_2 = "3y - 5 = 16"
    print(f"Testing Equation: {equation_2}")
    result_2 = math_solver.solve_linear_equation(equation_2)
    print(json.dumps(result_2, indent=4))
    print("-" * 40)

    # Test 3: Error handling check (Missing '=' sign)
    equation_3 = "5x + 10"
    print(f"Testing Invalid Equation: {equation_3}")
    result_3 = math_solver.solve_linear_equation(equation_3)
    print(json.dumps(result_3, indent=4))

# This guard ensures the code only runs if this file is executed directly,
# not if it is imported into another file.
if __name__ == "__main__":
    main()