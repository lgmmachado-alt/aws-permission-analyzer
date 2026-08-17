"""
Duplicate statement optimizer.
"""

from __future__ import annotations

import copy
import json

from ..base import Optimizer
from ..models import (
    OptimizationResult,
    OptimizationSuggestion,
    Severity,
)
from ..normalizer.statement_normalizer import StatementNormalizer


class DuplicateStatementOptimizer(Optimizer):
    """
    Removes duplicate IAM policy statements.
    """

    name = "Duplicate Statement Optimizer"
    priority = 10

    def __init__(self) -> None:
        self._normalizer = StatementNormalizer()

    def optimize(self, policy: dict) -> OptimizationResult:
        """
        Remove duplicated statements from a policy.
        """
        optimized = copy.deepcopy(policy)

        statements = optimized.setdefault("Statement", [])

        unique = []
        seen = set()
        removed = 0

        for statement in statements:
            normalized = self._normalizer.normalize(statement)
            fingerprint = self._fingerprint(normalized)

            if fingerprint in seen:
                removed += 1
                continue

            seen.add(fingerprint)
            unique.append(statement)

        optimized["Statement"] = unique

        result = OptimizationResult(
            policy=optimized,
            changed=removed > 0,
        )

        if removed:
            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Duplicate statements removed",
                    description=f"Removed {removed} duplicated statement(s).",
                    severity=Severity.INFO,
                )
            )

        return result

    @staticmethod
    def _fingerprint(statement: dict) -> str:
        """
        Generate a deterministic fingerprint.
        """
        return json.dumps(
            statement,
            sort_keys=True,
            separators=(",", ":"),
        )
