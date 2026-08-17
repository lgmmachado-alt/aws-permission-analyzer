"""
Action Merger Optimizer.
"""

from __future__ import annotations

from copy import deepcopy

from .base import Optimizer
from .models import (
    OptimizationResult,
    OptimizationSuggestion,
)


class ActionMerger(Optimizer):
    """
    Merge IAM statements that have the same:

        - Effect
        - Action

    by combining their resources.

    This optimization is semantically safe because it only
    unions the resource lists for identical actions.
    """

    name = "Action Merger"

    priority = 5

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        document = deepcopy(policy)

        statements = document.get(
            "Statement",
            [],
        )

        if len(statements) <= 1:
            return OptimizationResult(
                policy=document,
            )

        merged: dict[tuple, dict] = {}

        original = len(statements)

        for statement in statements:

            key = (
                statement["Effect"],
                self._freeze_action(
                    statement["Action"],
                ),
            )

            if key not in merged:

                merged[key] = {
                    "Effect": statement["Effect"],
                    "Action": deepcopy(
                        statement["Action"],
                    ),
                    "Resource": set(
                        self._normalize_resources(
                            statement["Resource"],
                        )
                    ),
                }

                continue

            merged[key]["Resource"].update(
                self._normalize_resources(
                    statement["Resource"],
                )
            )

        optimized = []

        for index, statement in enumerate(
            merged.values(),
            start=1,
        ):

            resources = sorted(
                statement["Resource"]
            )

            optimized.append(
                {
                    "Sid": f"Statement{index:04d}",
                    "Effect": statement["Effect"],
                    "Action": statement["Action"],
                    "Resource": (
                        resources[0]
                        if len(resources) == 1
                        else resources
                    ),
                }
            )

        document["Statement"] = optimized

        result = OptimizationResult(
            policy=document,
        )

        if len(optimized) != original:

            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Merged identical IAM actions",
                    description=(
                        f"Merged {original} statements "
                        f"into {len(optimized)}."
                    ),
                    before=original,
                    after=len(optimized),
                )
            )

        return result

    # ------------------------------------------------------------

    def _freeze_action(
        self,
        action,
    ):

        if isinstance(
            action,
            list,
        ):
            return tuple(
                sorted(action)
            )

        return action

    # ------------------------------------------------------------

    def _normalize_resources(
        self,
        resources,
    ):

        if isinstance(
            resources,
            str,
        ):
            return [resources]

        return resources
