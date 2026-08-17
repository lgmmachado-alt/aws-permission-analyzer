"""
Optimizer facade.
"""

from __future__ import annotations

from .models import OptimizationResult
from .pipeline import OptimizationPipeline
from .registry import build_pipeline


class PolicyOptimizer:
    """
    Facade responsible for executing the optimization pipeline.
    """

    def __init__(
        self,
        pipeline: OptimizationPipeline | None = None,
    ) -> None:
        self._pipeline = pipeline or build_pipeline()

    def optimize(self, policy: dict) -> OptimizationResult:
        """
        Optimize an IAM policy.

        Args:
            policy: IAM policy document.

        Returns:
            OptimizationResult.
        """
        return self._pipeline.optimize(policy)
