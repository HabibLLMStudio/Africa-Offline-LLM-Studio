"""
=========================================================
Africa Offline LLM Studio
Professional CAS Math Formatter V3.0 (Textbook Standard)

Author: Habib Aliyu Yunus
=========================================================
"""

from __future__ import annotations
from math_engine.result_schema import MathResult
from math_engine.latex_builder import latex_builder


class MathFormatter:
    """
    Passive rendering engine that formats MathResult objects 
    into professional CAS-grade Markdown without conversational prose.
    """

    DIVIDER = "\n------------------------------------------------------------\n"

    def build(self, result: MathResult) -> str:
        """Render a MathResult payload into textbook-grade Markdown."""
        if result.status == "error":
            return f"### ⚠️ Math Processing Error\n\n**Details:** {result.error_message or 'Invalid mathematical expression.'}"

        sections = []

        # 1. Topic Header
        sections.append(f"# {result.topic}\n")

        # 2. Problem
        sections.append(f"## Problem\n\n{latex_builder.inline(result.problem)}")

        # 3. Objective
        sections.append(f"## Objective\n\n{result.objective}")

        # 4. Given (Optional)
        if result.given:
            given_text = "\n".join([f"- {g}" for g in result.given])
            sections.append(f"## Given\n\n{given_text}")

        # 5. Mathematical Principle
        if result.principle:
            sections.append(f"## Mathematical Principle\n\n{result.principle}")

        # 6. Solution Steps (Concise, technical, non-conversational)
        steps_md = ["## Solution Steps\n"]
        for idx, step in enumerate(result.steps, 1):
            steps_md.append(f"### Step {idx} — {step.title}")
            if step.explanation:
                steps_md.append(f"{step.explanation}\n")
            if step.work:
                for expr in step.work:
                    steps_md.append(f"{latex_builder.render(expr)}")
                steps_md.append("")
        sections.append("\n".join(steps_md))

        # 7. Final Answer (Strictly isolated variable)
        sections.append(f"## Final Answer\n\n{latex_builder.inline(result.answer)}")

        # 8. Verification (LHS = RHS symbolic proof)
        if result.verification:
            ver = result.verification
            status_symbol = "✓ Verified" if ver.verified else "❌ Unverified"
            ver_text = f"Substitute {ver.details or ''}\n\n"
            if ver.lhs and ver.rhs:
                ver_text += f"$$\\text{{LHS}} = {ver.lhs}$$\n$$\\text{{RHS}} = {ver.rhs}$$\n\n$$\\text{{LHS}} = \\text{{RHS}}$$\n\n"
            ver_text += f"**{status_symbol}**"
            sections.append(f"## Verification\n\n{ver_text}")

        # 9. Key Concept
        if result.concept:
            sections.append(f"## Key Concept\n\n{result.concept}")

        # 10. Common Mistakes
        if result.common_mistakes:
            mistakes_text = "\n".join([f"• {m}" for m in result.common_mistakes])
            sections.append(f"## Common Mistakes\n\n{mistakes_text}")

        # 11. Examination Tip
        if result.exam_tip:
            sections.append(f"## Examination Tip\n\n{result.exam_tip}")

        # 12. Difficulty & Metadata
        metadata = [
            f"**Difficulty:** {result.difficulty}",
            f"**Curriculum Mapping:** {', '.join(result.curriculum_mapping)}",
            f"**Estimated Solving Time:** {result.estimated_time}",
            f"**Engine Confidence:** {result.confidence}"
        ]
        sections.append("## Metadata\n\n" + "\n".join(metadata))

        return self.DIVIDER.join(sections)


math_formatter = MathFormatter()