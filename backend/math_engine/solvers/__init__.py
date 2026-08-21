"""
Africa Offline LLM Studio
Mathematics Solver Package
"""

from .differentiation_solver import (
    DifferentiationSolver,
    differentiation_solver,
)

from .integration_solver import (
    IntegrationSolver,
    integration_solver,
)

__all__ = [
    "DifferentiationSolver",
    "differentiation_solver",
    "IntegrationSolver",
    "integration_solver",
]