"""
AWS Permission Analyzer

Redundant Action Optimizer.
"""

from __future__ import annotations

from copy import deepcopy

from awspa.optimizer.action_engine import ActionEngine
from awspa.optimizer.base import Optimizer
from awspa.optimizer.models import (
    OptimizationResult,
    OptimizationSuggestion,
)


class RedundantActionOptimizer(Optimizer):
    """
    Removes IAM actions already covered by wildcard permissions.

    Example:

        ec2:Describe*
        ec2:DescribeInstances

    becomes

        ec2:Describe*
    """

    name = "Redundant Action Optimizer"

    priority = 20

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        optimized = deepcopy(policy)

        result = OptimizationResult(
            policy=optimized
        )

        print()
        print("=" * 70)
        print("RedundantActionOptimizer")
        print("=" * 70)

        for index, statement in enumerate(
            optimized.get("Statement", []),
            start=1,
        ):

            actions = statement.get("Action")

            if actions is None:
                continue

            before = ActionEngine.normalize(actions)
            after = ActionEngine.remove_redundant(before)

            print(f"\nStatement {index}")
            print(f"Actions before : {len(before)}")
            print(f"Actions after  : {len(after)}")

            if before == after:
                print("Nenhuma ação redundante encontrada.")
                continue

            removed = sorted(set(before) - set(after))

            print(f"Removidas      : {len(removed)}")

            for action in removed:
                print(f"  - {action}")

            statement["Action"] = ActionEngine.serialize(after)

            result.changed = True

            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Removed redundant IAM actions",
                    description=(
                        f"Removed {len(removed)} action(s) already "
                        "covered by wildcard permissions."
                    ),
                    severity="LOW",
                    before=before,
                    after=after,
                )
            )

        print()
        print("=" * 70)
        print(
            f"Optimizer changed policy: {result.changed}"
        )
        print("=" * 70)

        return result
