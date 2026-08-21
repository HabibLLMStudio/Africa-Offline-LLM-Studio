"""
==========================================================
Local LLM Studio — Math Engine (SymPy Step-by-Step Generator)
==========================================================
"""

import sympy as sp
from typing import Dict, Any


class ExpandedMathEngine:

    @staticmethod
    def solve_matrix_det_step_by_step(matrix_str: str) -> Dict[str, Any]:
        """Calculates 3x3 matrix determinant and generates full Bard-style step-by-step LaTeX explanation."""
        try:
            # Parse matrix representation
            parsed_matrix = sp.sympify(matrix_str)
            if not isinstance(parsed_matrix, sp.Matrix):
                parsed_matrix = sp.Matrix(parsed_matrix)

            rows, cols = parsed_matrix.shape
            det_val = parsed_matrix.det()

            if rows == 3 and cols == 3:
                # Extract matrix elements
                a11, a12, a13 = parsed_matrix[0, 0], parsed_matrix[0, 1], parsed_matrix[0, 2]
                a21, a22, a23 = parsed_matrix[1, 0], parsed_matrix[1, 1], parsed_matrix[1, 2]
                a31, a32, a33 = parsed_matrix[2, 0], parsed_matrix[2, 1], parsed_matrix[2, 2]

                # 2x2 Sub-determinants (Minors)
                m11 = sp.Matrix([[a22, a23], [a32, a33]])
                m12 = sp.Matrix([[a21, a23], [a31, a33]])
                m13 = sp.Matrix([[a21, a22], [a31, a32]])

                d11 = m11.det()
                d12 = m12.det()
                d13 = m13.det()

                term1 = a11 * d11
                term2 = a12 * d12
                term3 = a13 * d13

                # Build Bard/Gemini style step-by-step markdown response
                explanation = f"""To find the determinant of the $3 \\times 3$ matrix $A$, we expand using **Cofactor Expansion** along the first row:

$$A = \\begin{{bmatrix}} {a11} & {a12} & {a13} \\\\ {a21} & {a22} & {a23} \\\\ {a31} & {a32} & {a33} \\end{{bmatrix}}$$

---

### **General Formula**
$$\\det(A) = a_{{11}} \\cdot \\det(M_{{11}}) - a_{{12}} \\cdot \\det(M_{{12}}) + a_{{13}} \\cdot \\det(M_{{13}})$$

Where $M_{{11}}, M_{{12}}, M_{{13}}$ are the $2 \\times 2$ sub-matrices remaining after removing the respective row and column.

---

### **Step 1: Calculate the $2 \\times 2$ Minors**

1. **First Minor ($M_{{11}}$):**
   $$\\det \\begin{{bmatrix}} {a22} & {a23} \\\\ {a32} & {a33} \\end{{bmatrix}} = ({a22})({a33}) - ({a23})({a32}) = {d11}$$

2. **Second Minor ($M_{{12}}$):**
   $$\\det \\begin{{bmatrix}} {a21} & {a23} \\\\ {a31} & {a33} \\end{{bmatrix}} = ({a21})({a33}) - ({a23})({a31}) = {d12}$$

3. **Third Minor ($M_{{13}}$):**
   $$\\det \\begin{{bmatrix}} {a21} & {a22} \\\\ {a31} & {a32} \\end{{bmatrix}} = ({a21})({a32}) - ({a22})({a31}) = {d13}$$

---

### **Step 2: Multiply by First-Row Coefficients**

* **Term 1:** $a_{{11}} \\cdot \\det(M_{{11}}) = ({a11}) \\cdot ({d11}) = {term1}$
* **Term 2:** $- a_{{12}} \\cdot \\det(M_{{12}}) = - ({a12}) \\cdot ({d12}) = {-term2}$
* **Term 3:** $+ a_{{13}} \\cdot \\det(M_{{13}}) = + ({a13}) \\cdot ({d13}) = {term3}$

---

### **Step 3: Combine Terms for Final Result**

$$\\det(A) = {term1} - ({term2}) + ({term3})$$

$$\\det(A) = \\mathbf{{{det_val}}}$$
"""
                return {"success": True, "type": "matrix_determinant", "formatted_explanation": explanation}

            # Generic fallback for non-3x3 matrices
            return {
                "success": True,
                "type": "matrix_determinant",
                "formatted_explanation": f"$$\\det(A) = {det_val}$$"
            }

        except Exception as e:
            return {"success": False, "error": str(e)}


math_engine = ExpandedMathEngine()