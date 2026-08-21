"""
=========================================================
Africa Offline LLM Studio
Statistics Engine

Author:
Habib Aliyu Yunus
=========================================================
"""

import statistics
import re

from math_engine.formatter import formatter


class StatisticsEngine:

    ###################################################
    # Statistics Solver
    ###################################################

    def solve(self, question):

        try:

            # Extract numbers from the question
            numbers = list(map(float, re.findall(r"-?\d+\.?\d*", question)))

            if len(numbers) == 0:

                return {

                    "success": False,

                    "error": "No numerical data found."

                }

            mean = statistics.mean(numbers)

            median = statistics.median(numbers)

            mode = None

            try:

                mode = statistics.mode(numbers)

            except:

                mode = "No unique mode"

            if len(numbers) > 1:

                variance = statistics.variance(numbers)

                std = statistics.stdev(numbers)

            else:

                variance = 0

                std = 0

            answer = f"""
Mean = {mean}

Median = {median}

Mode = {mode}

Variance = {variance}

Standard Deviation = {std}
"""

            steps = [

                "Extract numerical observations.",

                "Compute arithmetic mean.",

                "Compute median.",

                "Compute mode.",

                "Compute variance.",

                "Compute standard deviation."

            ]

            return formatter.format_result(

                problem=question,

                objective="Compute descriptive statistics.",

                steps=steps,

                answer=answer,

                explanation="Statistics summarize numerical data into meaningful measures.",

                exam_tip="Always arrange data before computing the median and mode."

            )

        except Exception as e:

            return {

                "success": False,

                "error": str(e)

            }