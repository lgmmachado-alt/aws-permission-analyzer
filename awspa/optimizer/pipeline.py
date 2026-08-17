"""
Optimization pipeline.
"""

from __future__ import annotations

import logging
import time

from .base import Optimizer
from .models import OptimizationResult


logger = logging.getLogger(__name__)


class OptimizationPipeline:
    """
    Executes registered optimizers in priority order.
    """

    def __init__(self) -> None:
        self._optimizers: list[Optimizer] = []

    def register(self, optimizer: Optimizer) -> None:
        """
        Register an optimizer.
        """
        self._optimizers.append(optimizer)
        self._optimizers.sort(key=lambda item: item.priority)

    def clear(self) -> None:
        """
        Remove all optimizers.
        """
        self._optimizers.clear()

    @property
    def optimizers(self) -> tuple[Optimizer, ...]:
        """
        Registered optimizers.
        """
        return tuple(self._optimizers)

    def optimize(self, policy: dict) -> OptimizationResult:
        """
        Execute the optimization pipeline.
        """
        result = OptimizationResult(policy=policy)

        for optimizer in self._optimizers:

            logger.info("Running optimizer: %s", optimizer.name)

            start = time.perf_counter()

            current = optimizer.optimize(result.policy)

            elapsed = time.perf_counter() - start

            logger.info(
                "%s finished in %.3f seconds",
                optimizer.name,
                elapsed,
            )

            result.policy = current.policy

            if current.changed:
                result.changed = True

            result.suggestions.extend(current.suggestions)

        return result
