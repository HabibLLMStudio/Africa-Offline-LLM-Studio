"""
============================================================
Africa Offline LLM Studio
Professional Geometry Solver
============================================================

Module:
    backend/math_engine/solvers/geometry_solver.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Deterministic geometry calculations using SymPy.

Supported Operations:
    1. Circle area
    2. Circle circumference
    3. Rectangle area
    4. Rectangle perimeter
    5. Triangle area
    6. Square area
    7. Square perimeter
    8. Cube volume
    9. Rectangular prism volume
    10. Cylinder volume
    11. Sphere volume

Design Principles:
    - Deterministic mathematical computation.
    - Natural-language geometry input.
    - SymPy-backed symbolic computation.
    - ASCII-safe internal formulas.
    - Separate LaTeX representation.
    - Standardized response structure.
    - Positive-dimension validation.
    - Safe error handling.
    - Easy future expansion.
    - No dependence on an external LLM for calculation.

Notes:
    This solver is intentionally deterministic. It extracts numeric
    dimensions from natural-language geometry questions and performs
    the actual mathematical computation with SymPy.
============================================================
"""

from __future__ import annotations

import logging
import re
from typing import Any, Optional

import sympy as sp


# ============================================================
# LOGGER
# ============================================================

logger = logging.getLogger("LocalLLMStudio.GeometrySolver")


# ============================================================
# CONSTANTS
# ============================================================

_NUMBER_PATTERN = r"-?(?:\d+(?:\.\d*)?|\.\d+)"

_OPERATION_UNSUPPORTED_MESSAGE = (
    "Unsupported geometry operation. Supported operations include "
    "circle area, circle circumference, rectangle area, "
    "rectangle perimeter, triangle area, square area, "
    "square perimeter, cube volume, rectangular prism volume, "
    "cylinder volume, and sphere volume."
)


# ============================================================
# GEOMETRY SOLVER
# ============================================================

class GeometrySolver:
    """
    Deterministic geometry solver.

    The solver accepts natural-language geometry questions,
    identifies the requested operation, extracts numerical
    dimensions, validates those dimensions, and performs
    the calculation using SymPy.
    """

    # ========================================================
    # PUBLIC SOLVER
    # ========================================================

    def solve(
        self,
        expression: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """
        Solve a geometry problem.

        Parameters
        ----------
        expression:
            Natural-language geometry question.

        **kwargs:
            Reserved for future solver options.

        Returns
        -------
        dict[str, Any]
            Standardized geometry response.
        """

        # ----------------------------------------------------
        # Validate input
        # ----------------------------------------------------

        if expression is None:
            return self._error(
                "No geometry expression was provided."
            )

        expression = str(expression).strip()

        if not expression:
            return self._error(
                "Empty geometry expression."
            )

        logger.info(
            "Geometry solver received: %s",
            expression,
        )

        try:
            # ------------------------------------------------
            # Normalize input
            # ------------------------------------------------

            cleaned = self._normalize(expression)

            logger.debug(
                "Normalized geometry expression: %s",
                cleaned,
            )

            # ------------------------------------------------
            # Detect operation
            # ------------------------------------------------

            operation = self._detect_operation(cleaned)

            logger.info(
                "Geometry operation detected: %s",
                operation,
            )

            # ------------------------------------------------
            # Route to specialized operation
            # ------------------------------------------------

            if operation == "circle_area":
                return self._circle_area(cleaned)

            if operation == "circle_circumference":
                return self._circle_circumference(cleaned)

            if operation == "rectangle_area":
                return self._rectangle_area(cleaned)

            if operation == "rectangle_perimeter":
                return self._rectangle_perimeter(cleaned)

            if operation == "triangle_area":
                return self._triangle_area(cleaned)

            if operation == "square_area":
                return self._square_area(cleaned)

            if operation == "square_perimeter":
                return self._square_perimeter(cleaned)

            if operation == "cube_volume":
                return self._cube_volume(cleaned)

            if operation == "rectangular_prism_volume":
                return self._rectangular_prism_volume(cleaned)

            if operation == "cylinder_volume":
                return self._cylinder_volume(cleaned)

            if operation == "sphere_volume":
                return self._sphere_volume(cleaned)

            # ------------------------------------------------
            # Unsupported operation
            # ------------------------------------------------

            return self._error(
                _OPERATION_UNSUPPORTED_MESSAGE,
                expression=expression,
            )

        except Exception as exc:
            logger.exception(
                "Unexpected geometry solver error: %s",
                exc,
            )

            return self._error(
                f"Geometry calculation failed: {exc}",
                expression=expression,
            )

    # ========================================================
    # NORMALIZATION
    # ========================================================

    def _normalize(
        self,
        expression: str,
    ) -> str:
        """
        Normalize natural-language geometry input.

        Examples
        --------
        "10 × 5"
            -> "length 10 width 5"

        "10 by 5"
            -> "length 10 width 5"

        "10 x 5"
            -> "length 10 width 5"

        "metres"
            -> "meters"
        """

        text = expression.lower().strip()

        # ----------------------------------------------------
        # Unicode mathematical symbols
        # ----------------------------------------------------

        replacements = {
            "×": "x",
            "·": "x",
            "−": "-",
            "–": "-",
            "—": "-",
        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        # ----------------------------------------------------
        # Unit normalization
        # ----------------------------------------------------

        unit_replacements = {
            "kilometres": "kilometers",
            "kilometre": "kilometer",
            "centimetres": "centimeters",
            "centimetre": "centimeter",
            "millimetres": "millimeters",
            "millimetre": "millimeter",
            "metres": "meters",
            "metre": "meter",
        }

        for old, new in unit_replacements.items():
            text = text.replace(old, new)

        # ----------------------------------------------------
        # Remove irrelevant unit phrases
        # ----------------------------------------------------

        text = re.sub(
            r"\bsquare\s+units?\b",
            "",
            text,
        )

        text = re.sub(
            r"\bcubic\s+units?\b",
            "",
            text,
        )

        # ----------------------------------------------------
        # Normalize numeric dimensions expressed as:
        #
        # 10 by 5
        # 10 x 5
        # 10 * 5
        #
        # Only convert when both sides are numeric.
        # ----------------------------------------------------

        dimension_pattern = (
            rf"({_NUMBER_PATTERN})"
            r"\s*(?:by|x|\*)\s*"
            rf"({_NUMBER_PATTERN})"
        )

        text = re.sub(
            dimension_pattern,
            r"length \1 width \2",
            text,
            flags=re.IGNORECASE,
        )

        # ----------------------------------------------------
        # Normalize whitespace
        # ----------------------------------------------------

        text = re.sub(
            r"\s+",
            " ",
            text,
        )

        return text.strip()

    # ========================================================
    # OPERATION DETECTION
    # ========================================================

    def _detect_operation(
        self,
        text: str,
    ) -> Optional[str]:
        """
        Determine the requested geometry operation.
        """

        text = text.lower().strip()

        # ----------------------------------------------------
        # Circle
        # ----------------------------------------------------

        if re.search(r"\bcircle\b", text):

            if re.search(
                r"\b(circumference|perimeter)\b",
                text,
            ):
                return "circle_circumference"

            if re.search(
                r"\barea\b",
                text,
            ):
                return "circle_area"

        # ----------------------------------------------------
        # Rectangle
        # ----------------------------------------------------

        if re.search(r"\brectangle\b", text):

            if re.search(
                r"\bperimeter\b",
                text,
            ):
                return "rectangle_perimeter"

            if re.search(
                r"\barea\b",
                text,
            ):
                return "rectangle_area"

            if (
                "length" in text
                and "width" in text
            ):
                return "rectangle_area"

        # ----------------------------------------------------
        # Triangle
        # ----------------------------------------------------

        if re.search(r"\btriangle\b", text):

            if re.search(
                r"\barea\b",
                text,
            ):
                return "triangle_area"

        # ----------------------------------------------------
        # Square
        # ----------------------------------------------------

        if re.search(r"\bsquare\b", text):

            if re.search(
                r"\bperimeter\b",
                text,
            ):
                return "square_perimeter"

            if re.search(
                r"\barea\b",
                text,
            ):
                return "square_area"

        # ----------------------------------------------------
        # Cube
        # ----------------------------------------------------

        if re.search(r"\bcube\b", text):

            if re.search(
                r"\bvolume\b",
                text,
            ):
                return "cube_volume"

        # ----------------------------------------------------
        # Rectangular prism / cuboid / rectangular box
        # ----------------------------------------------------

        if (
            re.search(
                r"\brectangular\s+prism\b",
                text,
            )
            or re.search(
                r"\bcuboid\b",
                text,
            )
            or re.search(
                r"\brectangular\s+box\b",
                text,
            )
        ):

            if re.search(
                r"\bvolume\b",
                text,
            ):
                return "rectangular_prism_volume"

        # ----------------------------------------------------
        # Cylinder
        # ----------------------------------------------------

        if re.search(
            r"\bcylinder\b",
            text,
        ):

            if re.search(
                r"\bvolume\b",
                text,
            ):
                return "cylinder_volume"

        # ----------------------------------------------------
        # Sphere
        # ----------------------------------------------------

        if re.search(
            r"\bsphere\b",
            text,
        ):

            if re.search(
                r"\bvolume\b",
                text,
            ):
                return "sphere_volume"

        return None

    # ========================================================
    # CIRCLE AREA
    # ========================================================

    def _circle_area(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the area of a circle.

        Formula:
            A = pi*r^2
        """

        radius = self._extract_number(
            text,
            [
                rf"\bradius\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
                rf"\br\s*(?:=|is)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if radius is None:
            return self._error(
                "Could not determine the circle radius.",
                expression=text,
            )

        validation_error = self._validate_dimension(
            radius,
            "circle radius",
            text,
        )

        if validation_error:
            return validation_error

        r = sp.sympify(radius)

        result = sp.simplify(
            sp.pi * r**2
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "A = pi*r^2\n\n"
            f"Step 2: Substitute r = {r}\n"
            f"A = pi*({r})^2\n\n"
            "Step 3: Calculate\n"
            f"A = {result}\n\n"
            "Approximate value\n"
            f"A ~= {approximate}\n\n"
            "Final Answer\n"
            f"A = {result} square units"
        )

        return self._success(
            operation="circle_area",
            expression=text,
            formula="A = pi*r^2",
            values={
                "radius": str(r),
            },
            result=result,
            answer=f"A = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # CIRCLE CIRCUMFERENCE
    # ========================================================

    def _circle_circumference(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the circumference of a circle.

        Formula:
            C = 2*pi*r
        """

        radius = self._extract_number(
            text,
            [
                rf"\bradius\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
                rf"\br\s*(?:=|is)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if radius is None:
            return self._error(
                "Could not determine the circle radius.",
                expression=text,
            )

        validation_error = self._validate_dimension(
            radius,
            "circle radius",
            text,
        )

        if validation_error:
            return validation_error

        r = sp.sympify(radius)

        result = sp.simplify(
            2 * sp.pi * r
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "C = 2*pi*r\n\n"
            f"Step 2: Substitute r = {r}\n"
            f"C = 2*pi*({r})\n\n"
            "Step 3: Calculate\n"
            f"C = {result}\n\n"
            "Approximate value\n"
            f"C ~= {approximate}\n\n"
            "Final Answer\n"
            f"C = {result} units"
        )

        return self._success(
            operation="circle_circumference",
            expression=text,
            formula="C = 2*pi*r",
            values={
                "radius": str(r),
            },
            result=result,
            answer=f"C = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # RECTANGLE AREA
    # ========================================================

    def _rectangle_area(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the area of a rectangle.

        Formula:
            A = l*w
        """

        length = self._extract_number(
            text,
            [
                rf"\blength\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
                rf"\blong\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        width = self._extract_number(
            text,
            [
                rf"\bwidth\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
                rf"\bwide\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        # ----------------------------------------------------
        # Fallback for expressions such as:
        #
        # rectangle 10 x 5
        # rectangle 10 * 5
        # ----------------------------------------------------

        if length is None or width is None:

            dimensions = re.search(
                rf"({_NUMBER_PATTERN})"
                r"\s*(?:x|\*)\s*"
                rf"({_NUMBER_PATTERN})",
                text,
                flags=re.IGNORECASE,
            )

            if dimensions:

                if length is None:
                    length = dimensions.group(1)

                if width is None:
                    width = dimensions.group(2)

        # ----------------------------------------------------
        # Validate presence
        # ----------------------------------------------------

        if length is None:
            return self._error(
                "Could not determine the rectangle length.",
                expression=text,
            )

        if width is None:
            return self._error(
                "Could not determine the rectangle width.",
                expression=text,
            )

        # ----------------------------------------------------
        # Validate dimensions
        # ----------------------------------------------------

        length_error = self._validate_dimension(
            length,
            "rectangle length",
            text,
        )

        if length_error:
            return length_error

        width_error = self._validate_dimension(
            width,
            "rectangle width",
            text,
        )

        if width_error:
            return width_error

        l = sp.sympify(length)
        w = sp.sympify(width)

        result = sp.simplify(
            l * w
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "A = l*w\n\n"
            "Step 2: Substitute\n"
            f"A = ({l})({w})\n\n"
            "Step 3: Calculate\n"
            f"A = {result}\n\n"
            "Approximate value\n"
            f"A ~= {approximate}\n\n"
            "Final Answer\n"
            f"A = {result} square units"
        )

        return self._success(
            operation="rectangle_area",
            expression=text,
            formula="A = l*w",
            values={
                "length": str(l),
                "width": str(w),
            },
            result=result,
            answer=f"A = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # RECTANGLE PERIMETER
    # ========================================================

    def _rectangle_perimeter(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the perimeter of a rectangle.

        Formula:
            P = 2(l+w)
        """

        length = self._extract_number(
            text,
            [
                rf"\blength\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        width = self._extract_number(
            text,
            [
                rf"\bwidth\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if length is None:
            return self._error(
                "Could not determine the rectangle length.",
                expression=text,
            )

        if width is None:
            return self._error(
                "Could not determine the rectangle width.",
                expression=text,
            )

        length_error = self._validate_dimension(
            length,
            "rectangle length",
            text,
        )

        if length_error:
            return length_error

        width_error = self._validate_dimension(
            width,
            "rectangle width",
            text,
        )

        if width_error:
            return width_error

        l = sp.sympify(length)
        w = sp.sympify(width)

        result = sp.simplify(
            2 * (l + w)
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "P = 2(l+w)\n\n"
            "Step 2: Substitute\n"
            f"P = 2({l}+{w})\n\n"
            "Step 3: Calculate\n"
            f"P = {result}\n\n"
            "Approximate value\n"
            f"P ~= {approximate}\n\n"
            "Final Answer\n"
            f"P = {result} units"
        )

        return self._success(
            operation="rectangle_perimeter",
            expression=text,
            formula="P = 2(l+w)",
            values={
                "length": str(l),
                "width": str(w),
            },
            result=result,
            answer=f"P = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # TRIANGLE AREA
    # ========================================================

    def _triangle_area(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the area of a triangle.

        Formula:
            A = 1/2*b*h
        """

        base = self._extract_number(
            text,
            [
                rf"\bbase\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        height = self._extract_number(
            text,
            [
                rf"\bheight\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if base is None:
            return self._error(
                "Could not determine the triangle base.",
                expression=text,
            )

        if height is None:
            return self._error(
                "Could not determine the triangle height.",
                expression=text,
            )

        base_error = self._validate_dimension(
            base,
            "triangle base",
            text,
        )

        if base_error:
            return base_error

        height_error = self._validate_dimension(
            height,
            "triangle height",
            text,
        )

        if height_error:
            return height_error

        b = sp.sympify(base)
        h = sp.sympify(height)

        result = sp.simplify(
            sp.Rational(1, 2) * b * h
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "A = 1/2*b*h\n\n"
            "Step 2: Substitute\n"
            f"A = 1/2*({b})*({h})\n\n"
            "Step 3: Calculate\n"
            f"A = {result}\n\n"
            "Approximate value\n"
            f"A ~= {approximate}\n\n"
            "Final Answer\n"
            f"A = {result} square units"
        )

        return self._success(
            operation="triangle_area",
            expression=text,
            formula="A = 1/2*b*h",
            values={
                "base": str(b),
                "height": str(h),
            },
            result=result,
            answer=f"A = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # SQUARE AREA
    # ========================================================

    def _square_area(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the area of a square.

        Formula:
            A = s^2
        """

        side = self._extract_number(
            text,
            [
                rf"\bside\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if side is None:
            return self._error(
                "Could not determine the square side length.",
                expression=text,
            )

        validation_error = self._validate_dimension(
            side,
            "square side length",
            text,
        )

        if validation_error:
            return validation_error

        s = sp.sympify(side)

        result = sp.simplify(
            s**2
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "A = s^2\n\n"
            f"Step 2: Substitute s = {s}\n"
            f"A = ({s})^2\n\n"
            "Step 3: Calculate\n"
            f"A = {result}\n\n"
            "Approximate value\n"
            f"A ~= {approximate}\n\n"
            "Final Answer\n"
            f"A = {result} square units"
        )

        return self._success(
            operation="square_area",
            expression=text,
            formula="A = s^2",
            values={
                "side": str(s),
            },
            result=result,
            answer=f"A = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # SQUARE PERIMETER
    # ========================================================

    def _square_perimeter(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the perimeter of a square.

        Formula:
            P = 4s
        """

        side = self._extract_number(
            text,
            [
                rf"\bside\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if side is None:
            return self._error(
                "Could not determine the square side length.",
                expression=text,
            )

        validation_error = self._validate_dimension(
            side,
            "square side length",
            text,
        )

        if validation_error:
            return validation_error

        s = sp.sympify(side)

        result = sp.simplify(
            4 * s
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "P = 4s\n\n"
            f"Step 2: Substitute s = {s}\n"
            f"P = 4({s})\n\n"
            "Step 3: Calculate\n"
            f"P = {result}\n\n"
            "Approximate value\n"
            f"P ~= {approximate}\n\n"
            "Final Answer\n"
            f"P = {result} units"
        )

        return self._success(
            operation="square_perimeter",
            expression=text,
            formula="P = 4s",
            values={
                "side": str(s),
            },
            result=result,
            answer=f"P = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # CUBE VOLUME
    # ========================================================

    def _cube_volume(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the volume of a cube.

        Formula:
            V = s^3
        """

        side = self._extract_number(
            text,
            [
                rf"\bside\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if side is None:
            return self._error(
                "Could not determine the cube side length.",
                expression=text,
            )

        validation_error = self._validate_dimension(
            side,
            "cube side length",
            text,
        )

        if validation_error:
            return validation_error

        s = sp.sympify(side)

        result = sp.simplify(
            s**3
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "V = s^3\n\n"
            f"Step 2: Substitute s = {s}\n"
            f"V = ({s})^3\n\n"
            "Step 3: Calculate\n"
            f"V = {result}\n\n"
            "Approximate value\n"
            f"V ~= {approximate}\n\n"
            "Final Answer\n"
            f"V = {result} cubic units"
        )

        return self._success(
            operation="cube_volume",
            expression=text,
            formula="V = s^3",
            values={
                "side": str(s),
            },
            result=result,
            answer=f"V = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # RECTANGULAR PRISM VOLUME
    # ========================================================

    def _rectangular_prism_volume(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the volume of a rectangular prism.

        Formula:
            V = l*w*h
        """

        length = self._extract_number(
            text,
            [
                rf"\blength\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        width = self._extract_number(
            text,
            [
                rf"\bwidth\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        height = self._extract_number(
            text,
            [
                rf"\bheight\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if length is None:
            return self._error(
                "Could not determine the prism length.",
                expression=text,
            )

        if width is None:
            return self._error(
                "Could not determine the prism width.",
                expression=text,
            )

        if height is None:
            return self._error(
                "Could not determine the prism height.",
                expression=text,
            )

        # ----------------------------------------------------
        # Validate dimensions
        # ----------------------------------------------------

        for value, name in (
            (length, "prism length"),
            (width, "prism width"),
            (height, "prism height"),
        ):
            validation_error = self._validate_dimension(
                value,
                name,
                text,
            )

            if validation_error:
                return validation_error

        l = sp.sympify(length)
        w = sp.sympify(width)
        h = sp.sympify(height)

        result = sp.simplify(
            l * w * h
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "V = l*w*h\n\n"
            "Step 2: Substitute\n"
            f"V = ({l})({w})({h})\n\n"
            "Step 3: Calculate\n"
            f"V = {result}\n\n"
            "Approximate value\n"
            f"V ~= {approximate}\n\n"
            "Final Answer\n"
            f"V = {result} cubic units"
        )

        return self._success(
            operation="rectangular_prism_volume",
            expression=text,
            formula="V = l*w*h",
            values={
                "length": str(l),
                "width": str(w),
                "height": str(h),
            },
            result=result,
            answer=f"V = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # CYLINDER VOLUME
    # ========================================================

    def _cylinder_volume(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the volume of a cylinder.

        Formula:
            V = pi*r^2*h
        """

        radius = self._extract_number(
            text,
            [
                rf"\bradius\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        height = self._extract_number(
            text,
            [
                rf"\bheight\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if radius is None:
            return self._error(
                "Could not determine the cylinder radius.",
                expression=text,
            )

        if height is None:
            return self._error(
                "Could not determine the cylinder height.",
                expression=text,
            )

        radius_error = self._validate_dimension(
            radius,
            "cylinder radius",
            text,
        )

        if radius_error:
            return radius_error

        height_error = self._validate_dimension(
            height,
            "cylinder height",
            text,
        )

        if height_error:
            return height_error

        r = sp.sympify(radius)
        h = sp.sympify(height)

        result = sp.simplify(
            sp.pi * r**2 * h
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "V = pi*r^2*h\n\n"
            f"Step 2: Substitute r = {r}, h = {h}\n"
            f"V = pi*({r})^2*({h})\n\n"
            "Step 3: Calculate\n"
            f"V = {result}\n\n"
            "Approximate value\n"
            f"V ~= {approximate}\n\n"
            "Final Answer\n"
            f"V = {result} cubic units"
        )

        return self._success(
            operation="cylinder_volume",
            expression=text,
            formula="V = pi*r^2*h",
            values={
                "radius": str(r),
                "height": str(h),
            },
            result=result,
            answer=f"V = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # SPHERE VOLUME
    # ========================================================

    def _sphere_volume(
        self,
        text: str,
    ) -> dict[str, Any]:
        """
        Calculate the volume of a sphere.

        Formula:
            V = (4/3)*pi*r^3
        """

        radius = self._extract_number(
            text,
            [
                rf"\bradius\s*(?:=|is|of)?\s*({_NUMBER_PATTERN})",
            ],
        )

        if radius is None:
            return self._error(
                "Could not determine the sphere radius.",
                expression=text,
            )

        validation_error = self._validate_dimension(
            radius,
            "sphere radius",
            text,
        )

        if validation_error:
            return validation_error

        r = sp.sympify(radius)

        result = sp.simplify(
            sp.Rational(4, 3)
            * sp.pi
            * r**3
        )

        approximate = self._approximate(result)

        solution = (
            "Step 1: Formula\n"
            "V = (4/3)*pi*r^3\n\n"
            f"Step 2: Substitute r = {r}\n"
            f"V = (4/3)*pi*({r})^3\n\n"
            "Step 3: Calculate\n"
            f"V = {result}\n\n"
            "Approximate value\n"
            f"V ~= {approximate}\n\n"
            "Final Answer\n"
            f"V = {result} cubic units"
        )

        return self._success(
            operation="sphere_volume",
            expression=text,
            formula="V = (4/3)*pi*r^3",
            values={
                "radius": str(r),
            },
            result=result,
            answer=f"V = {result}",
            approximate=approximate,
            solution=solution,
        )

    # ========================================================
    # NUMBER EXTRACTION
    # ========================================================

    @staticmethod
    def _extract_number(
        text: str,
        patterns: list[str],
    ) -> Optional[str]:
        """
        Extract the first numeric value matching one of
        the supplied regular-expression patterns.
        """

        for pattern in patterns:

            match = re.search(
                pattern,
                text,
                flags=re.IGNORECASE,
            )

            if match:
                return match.group(1)

        return None

    # ========================================================
    # DIMENSION VALIDATION
    # ========================================================

    @staticmethod
    def _validate_dimension(
        value: str,
        name: str,
        expression: str,
    ) -> Optional[dict[str, Any]]:
        """
        Validate a geometric dimension.

        Geometry dimensions must be real numbers
        greater than zero.
        """

        try:
            number = sp.sympify(value)

        except (
            TypeError,
            ValueError,
            sp.SympifyError,
        ):
            return {
                "status": "error",
                "handled_by_sympy": False,
                "is_math": True,
                "intent": "geometry",
                "message": (
                    f"Invalid value for {name}: {value}"
                ),
                "expression": expression,
            }

        # ----------------------------------------------------
        # Real-number validation
        # ----------------------------------------------------

        if number.is_real is False:
            return {
                "status": "error",
                "handled_by_sympy": False,
                "is_math": True,
                "intent": "geometry",
                "message": (
                    f"The {name} must be a real number."
                ),
                "expression": expression,
            }

        # ----------------------------------------------------
        # Positive-number validation
        # ----------------------------------------------------

        try:
            if number <= 0:
                return {
                    "status": "error",
                    "handled_by_sympy": False,
                    "is_math": True,
                    "intent": "geometry",
                    "message": (
                        f"The {name} must be greater than zero."
                    ),
                    "expression": expression,
                }

        except TypeError:
            return {
                "status": "error",
                "handled_by_sympy": False,
                "is_math": True,
                "intent": "geometry",
                "message": (
                    f"The {name} must be a valid positive number."
                ),
                "expression": expression,
            }

        return None

    # ========================================================
    # APPROXIMATION
    # ========================================================

    @staticmethod
    def _approximate(
        result: sp.Expr,
    ) -> str:
        """
        Return a decimal approximation rounded to two
        decimal places.
        """

        try:
            value = sp.N(result, 15)

            return f"{float(value):.2f}"

        except (
            TypeError,
            ValueError,
            OverflowError,
        ):
            return str(result)

    # ========================================================
    # STANDARD SUCCESS RESPONSE
    # ========================================================

    @staticmethod
    def _success(
        *,
        operation: str,
        expression: str,
        formula: str,
        values: dict[str, str],
        result: sp.Expr,
        answer: str,
        approximate: str,
        solution: str,
    ) -> dict[str, Any]:
        """
        Build a standardized successful geometry response.
        """

        return {
            "status": "success",
            "handled_by_sympy": True,
            "is_math": True,
            "intent": "geometry",
            "operation": operation,
            "expression": expression,
            "formula": formula,
            "values": values,
            "result": str(result),
            "raw_result": result,
            "answer": answer,
            "approximate": approximate,
            "solution": solution,
            "latex": sp.latex(result),
        }

    # ========================================================
    # STANDARD ERROR RESPONSE
    # ========================================================

    @staticmethod
    def _error(
        message: str,
        expression: str = "",
    ) -> dict[str, Any]:
        """
        Build a standardized geometry error response.
        """

        return {
            "status": "error",
            "handled_by_sympy": False,
            "is_math": True,
            "intent": "geometry",
            "message": message,
            "expression": expression,
        }


# ============================================================
# SINGLETON
# ============================================================

geometry_solver = GeometrySolver()


# ============================================================
# DIRECT MODULE TEST
# ============================================================

if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s - "
            "%(name)s - "
            "%(levelname)s - "
            "%(message)s"
        ),
    )

    test_questions = [

        # ----------------------------------------------------
        # Circle
        # ----------------------------------------------------

        "What is the area of a circle with radius 7",

        "Find the circumference of a circle with radius 7",

        # ----------------------------------------------------
        # Rectangle
        # ----------------------------------------------------

        "Find the area of a rectangle with length 10 and width 5",

        "Find the perimeter of a rectangle with length 10 and width 5",

        "Find the area of a rectangle 10 x 5",

        "Find the area of a rectangle 10 by 5",

        # ----------------------------------------------------
        # Triangle
        # ----------------------------------------------------

        "Find the area of a triangle with base 10 and height 6",

        # ----------------------------------------------------
        # Square
        # ----------------------------------------------------

        "Find the area of a square with side 8",

        "Find the perimeter of a square with side 8",

        # ----------------------------------------------------
        # Cube
        # ----------------------------------------------------

        "Find the volume of a cube with side 5",

        # ----------------------------------------------------
        # Rectangular prism
        # ----------------------------------------------------

        (
            "Find the volume of a rectangular prism "
            "with length 10 width 5 height 4"
        ),

        (
            "Find the volume of a cuboid "
            "with length 10 width 5 height 4"
        ),

        (
            "Find the volume of a rectangular box "
            "with length 10 width 5 height 4"
        ),

        # ----------------------------------------------------
        # Cylinder
        # ----------------------------------------------------

        "Find the volume of a cylinder with radius 3 and height 10",

        # ----------------------------------------------------
        # Sphere
        # ----------------------------------------------------

        "Find the volume of a sphere with radius 3",

        # ----------------------------------------------------
        # Validation tests
        # ----------------------------------------------------

        "Find the area of a circle with radius -7",

        "Find the area of a square with side 0",

        # ----------------------------------------------------
        # Unsupported operation
        # ----------------------------------------------------

        "Find the area of a trapezium with base 10 and height 5",
    ]

    print()
    print("=" * 78)
    print("AFRICA OFFLINE LLM STUDIO - GEOMETRY SOLVER TEST")
    print("=" * 78)

    for question in test_questions:

        print()
        print("-" * 78)
        print(f"Question: {question}")
        print("-" * 78)

        result = geometry_solver.solve(question)

        print("Status:", result.get("status"))
        print("Operation:", result.get("operation"))
        print("Answer:", result.get("answer"))
        print("Approximate:", result.get("approximate"))
        print("Message:", result.get("message"))

    print()
    print("=" * 78)
    print("GEOMETRY SOLVER TEST COMPLETED")
    print("=" * 78)