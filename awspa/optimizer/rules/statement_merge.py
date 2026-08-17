"""
Statement merge optimizer.
"""

from __future__ import annotations

import copy
import json
from collections import defaultdict

from ..base import Optimizer
from ..models import (
    OptimizationResult,
    OptimizationSuggestion,
    Severity,
)
from ..normalizer.statement_normalizer import StatementNormalizer


class StatementMergeOptimizer(Optimizer):
    """
    Merge compatible IAM statements.
    """

    name = "Statement Merge Optimizer"
    priority = 30

    def __init__(self) -> None:
        self._normalizer = StatementNormalizer()

    def optimize(self, policy: dict) -> OptimizationResult:
        optimized = copy.deepcopy(policy)

        statements = optimized.get("Statement", [])

        groups: dict[str, list[dict]] = defaultdict(list)

        for statement in statements:
            key = self._merge_key(statement)
            groups[key].append(statement)

        merged_statements: list[dict] = []
        merged_count = 0

        for group in groups.values():

            if len(group) == 1:
                merged_statements.append(group[0])
                continue

            merged = copy.deepcopy(group[0])

            actions: list[str] = []

            for statement in group:
                value = statement.get("Action", [])

                if isinstance(value, str):
                    actions.append(value)
                else:
                    actions.extend(value)

            merged["Action"] = actions
            merged = self._normalizer.normalize(merged)

            merged_statements.append(merged)
            merged_count += len(group) - 1

        optimized["Statement"] = merged_statements

        result = OptimizationResult(
            policy=optimized,
            changed=merged_count > 0,
        )

        if merged_count:
            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Statements merged",
                    description=f"Merged {merged_count} statement(s).",
                    severity=Severity.INFO,
                )
            )

        return result

    @staticmethod
    def _merge_key(statement: dict) -> str:
        """
        Generate a grouping key for mergeable statements.
        """

        key = {
            "Effect": statement.get("Effect"),
            "Resource": statement.get("Resource"),
            "Condition": statement.get("Condition"),
            "Principal": statement.get("Principal"),
            "NotPrincipal": statement.get("NotPrincipal"),
            "NotResource": statement.get("NotResource"),
        }

        return json.dumps(
            key,
            sort_keys=True,
            separators=(",", ":"),
        )
