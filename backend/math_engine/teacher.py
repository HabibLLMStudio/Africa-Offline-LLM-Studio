"""
=========================================================
Africa Offline LLM Studio
Teacher Engine

Author:
Habib Aliyu Yunus
=========================================================
"""


class TeacherEngine:

    def teach(self, topic):

        topic = topic.lower()

        ##############################################

        if "linear equation" in topic:

            return """
📘 CONCEPT

Linear Equation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📖 Definition

A linear equation is an equation whose highest power of the variable is 1.

Example:

2x + 5 = 11

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🧠 Why do we solve it?

To find the unknown value that makes both sides equal.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 Procedure

Step 1

Collect like terms.

Step 2

Move constants.

Step 3

Divide by the coefficient.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠ Common Mistakes

• Forgetting to change signs.

• Dividing only one side.

• Mixing like and unlike terms.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 Exam Tip

Always check your answer by substituting it back into the original equation.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 Practice Question

Solve:

4x + 8 = 28

Answer:

x = 5
"""

        ##############################################

        if "differentiation" in topic:

            return """
📘 CONCEPT

Differentiation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📖 Definition

Differentiation measures the rate at which one quantity changes with respect to another.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Power Rule

If

y = xⁿ

Then

dy/dx = nxⁿ⁻¹

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Example

Differentiate

5x⁴

Answer

20x³

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠ Common Mistakes

• Forgetting to reduce the exponent.

• Differentiating constants incorrectly.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 Practice

Differentiate

8x⁵ − 4x² + 6
"""

        ##############################################

        return None


teacher = TeacherEngine()