from .base import Optimizer
from .models import OptimizationResult


class NoOpOptimizer(Optimizer):

    name = "No Operation"

    priority = 0

    def optimize(self, policy: dict) -> OptimizationResult:
        return OptimizationResult(policy=policy)
