"""
=========================================================
Africa Offline LLM Studio
Geometry Engine

Author:
Habib Aliyu Yunus
=========================================================
"""

import math
import re

from math_engine.formatter import formatter


class GeometryEngine:

    ####################################################
    # Main Geometry Solver
    ####################################################

    def solve(self, question):

        question = question.lower()

        ####################################################
        # Circle Area
        ####################################################

        if "area of circle" in question:

            radius = self.extract_number(question)

            area = math.pi * radius ** 2

            return formatter.format_result(

                problem=question,

                objective="Find the area of a circle.",

                steps=[

                    "Identify the radius.",

                    "Apply A = πr².",

                    "Substitute the radius."

                ],

                answer=f"{area:.2f}",

                explanation="The area of a circle depends on the square of its radius.",

                exam_tip="Always square the radius before multiplying by π."

            )

        ####################################################
        # Circumference
        ####################################################

        if "circumference" in question:

            radius = self.extract_number(question)

            c = 2 * math.pi * radius

            return formatter.format_result(

                problem=question,

                objective="Find circumference.",

                steps=[

                    "Identify radius.",

                    "Apply C = 2πr."

                ],

                answer=f"{c:.2f}",

                explanation="Circumference measures the distance around the circle.",

                exam_tip="Use π = 22/7 unless otherwise instructed."

            )

        ####################################################
        # Rectangle Area
        ####################################################

        if "rectangle" in question and "area" in question:

            nums = self.extract_numbers(question)

            if len(nums) >= 2:

                l = nums[0]

                w = nums[1]

                area = l * w

                return formatter.format_result(

                    problem=question,

                    objective="Find rectangle area.",

                    steps=[

                        "Identify length.",

                        "Identify width.",

                        "Multiply length by width."

                    ],

                    answer=area,

                    explanation="Area measures the space inside the rectangle.",

                    exam_tip="Area = Length × Width."

                )

        ####################################################
        # Triangle Area
        ####################################################

        if "triangle" in question:

            nums = self.extract_numbers(question)

            if len(nums) >= 2:

                b = nums[0]

                h = nums[1]

                area = 0.5 * b * h

                return formatter.format_result(

                    problem=question,

                    objective="Find triangle area.",

                    steps=[

                        "Identify base.",

                        "Identify height.",

                        "Apply ½ × base × height."

                    ],

                    answer=area,

                    explanation="A triangle occupies half the area of a rectangle with the same base and height.",

                    exam_tip="Never forget the ½."

                )

        ####################################################
        # Default
        ####################################################

        return {

            "success": False,

            "error": "Geometry question not yet supported."

        }

    ####################################################
    # Helpers
    ####################################################

    def extract_number(self, text):

        numbers = re.findall(r"\d+\.?\d*", text)

        return float(numbers[0])

    def extract_numbers(self, text):

        numbers = re.findall(r"\d+\.?\d*", text)

        return list(map(float, numbers))