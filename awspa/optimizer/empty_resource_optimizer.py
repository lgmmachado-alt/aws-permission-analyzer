"""
AWS Permission Analyzer

Remove empty resources from IAM policy statements.
"""

from __future__ import annotations

from awspa.optimizer.base import Optimizer
from awspa.optimizer.models import OptimizationResult


class EmptyResourceOptimizer(Optimizer):
    """
    Removes invalid resources from policy statements.
    """

    name = "Empty Resource Optimizer"

    priority = 20

    # ---------------------------------------------------------

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        for statement in policy.get(
            "Statement",
            [],
        ):

            resources = statement.get(
                "Resource",
                [],
            )

            if not isinstance(
                resources,
                list,
            ):
                continue

            statement["Resource"] = [
                resource
                for resource in resources
                if resource not in (
                    None,
                    "",
                    [],
                )
            ]

        return OptimizationResult(
            policy=policy,
        )
