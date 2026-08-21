"""
=========================================================
Africa Offline LLM Studio
Exam OCR Repair Engine

Author:
Habib Aliyu Yunus
=========================================================
"""

import re


class ExamRepairEngine:

    def repair(self, question: str):

        repaired = question

        notes = []

        ###############################################
        # Convert collapsed powers
        ###############################################

        repaired = re.sub(r'(\d+)\s*2\b', r'\1²', repaired)
        repaired = re.sub(r'(\d+)\s*3\b', r'\1³', repaired)

        ###############################################
        # Convert x2
        ###############################################

        repaired = re.sub(r'x\s*2\b', 'x²', repaired)
        repaired = re.sub(r'x\s*3\b', 'x³', repaired)

        ###############################################
        # Convert t2
        ###############################################

        repaired = re.sub(r't\s*2\b', 't²', repaired)
        repaired = re.sub(r't\s*3\b', 't³', repaired)

        ###############################################
        # Convert y2
        ###############################################

        repaired = re.sub(r'y\s*2\b', 'y²', repaired)

        ###############################################
        # Integration notation cleanup
        ###############################################

        repaired = repaired.replace("dx", " d x")

        ###############################################
        # OCR notice
        ###############################################

        if repaired != question:

            notes.append(
                "OCR Repair Applied: mathematical superscripts restored."
            )

        return repaired, notes


repair_engine = ExamRepairEngine()