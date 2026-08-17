"""
Base classes for policy optimizers.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .models import OptimizationResult


class Optimizer(ABC):
    """
    Base class for every policy optimizer.

    Each optimizer performs a single optimization step and returns an
    OptimizationResult.
    """

    #: Friendly optimizer name
    name: str = "Optimizer"

    #: Execution order (lower runs first)
    priority: int = 100

    @abstractmethod
    def optimize(self, policy: dict) -> OptimizationResult:
        """
        Optimize an IAM policy.

        Args:
            policy: IAM policy document.

        Returns:
            OptimizationResult containing the optimized policy and any
            generated suggestions.
        """
        raise NotImplementedError

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(priority={self.priority})"
