"""
AWS Permission Analyzer

Remove duplicated resources from IAM policy statements.
"""

from __future__ import annotations

from awspa.optimizer.base import Optimizer
from awspa.optimizer.models import (
    OptimizationResult,
    OptimizationSuggestion,
    Severity,
)


class DuplicateResourceOptimizer(Optimizer):
    """
    Removes duplicated resources inside each statement.
    """

    name = "Duplicate Resource Optimizer"

    priority = 30

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        result = OptimizationResult(
            policy=policy,
        )

        for statement in policy.get(
            "Statement",
            [],
        ):

            resources = statement.get(
                "Resource"
            )

            #
            # Skip wildcard or string resources.
            #
            if not isinstance(
                resources,
                list,
            ):
                continue

            before = len(resources)

            unique = list(
                dict.fromkeys(resources)
            )

            if before == len(unique):
                continue

            statement["Resource"] = unique

            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Duplicated resources removed",
                    description=(
                        f"Removed {before - len(unique)} "
                        "duplicated resources."
                    ),
                    severity=Severity.INFO,
                    before=before,
                    after=len(unique),
                )
            )

        return result
