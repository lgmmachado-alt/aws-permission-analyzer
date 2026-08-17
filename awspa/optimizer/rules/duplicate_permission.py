"""
Duplicate permission optimizer.
"""

from __future__ import annotations

import copy
import fnmatch

from ..base import Optimizer
from ..models import (
    OptimizationResult,
    OptimizationSuggestion,
    Severity,
)
from ..normalizer.statement_normalizer import StatementNormalizer


class DuplicatePermissionOptimizer(Optimizer):
    """
    Removes redundant actions already covered by wildcard permissions.
    """

    name = "Duplicate Permission Optimizer"
    priority = 20

    def __init__(self) -> None:
        self._normalizer = StatementNormalizer()

    def optimize(self, policy: dict) -> OptimizationResult:
        optimized = copy.deepcopy(policy)

        statements = optimized.get("Statement", [])

        removed = 0

        for statement in statements:

            normalized = self._normalizer.normalize(statement)

            actions = normalized.get("Action")

            if not isinstance(actions, list):
                continue

            filtered = self._remove_redundant(actions)

            removed += len(actions) - len(filtered)

            statement["Action"] = filtered

        result = OptimizationResult(
            policy=optimized,
            changed=removed > 0,
        )

        if removed:
            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Redundant permissions removed",
                    description=f"Removed {removed} redundant action(s).",
                    severity=Severity.INFO,
                )
            )

        return result

    @staticmethod
    def _remove_redundant(actions: list[str]) -> list[str]:
        kept: list[str] = []

        for action in sorted(set(actions)):

            redundant = False

            for existing in kept:

                if "*" in existing and fnmatch.fnmatch(action, existing):
                    redundant = True
                    break

            if not redundant:
                kept.append(action)

        return kept
