"""
Statement Merger Optimizer.
"""

from __future__ import annotations

from copy import deepcopy

from .base import Optimizer
from .models import (
    OptimizationResult,
    OptimizationSuggestion,
)


class StatementMerger(Optimizer):
    """
    Merge only IDENTICAL IAM statements.

    Statements are considered compatible only when they have the same:

        - Effect
        - Action(s)
        - Resource(s)

    This avoids destroying the Least Privilege policy generated
    by the StatementBuilder.
    """

    name = "Statement Merger"

    priority = 10

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        document = deepcopy(policy)

        statements = document.get("Statement", [])

        if len(statements) <= 1:
            return OptimizationResult(policy=document)

        merged: dict[tuple, dict] = {}

        original_count = len(statements)

        for statement in statements:

            key = self._group_key(statement)

            if key not in merged:

                merged[key] = {
                    "Effect": statement["Effect"],
                    "Resource": deepcopy(statement["Resource"]),
                    "Action": set(
                        self._normalize_actions(
                            statement["Action"]
                        )
                    ),
                }

                continue

            #
            # Only merge identical statements.
            #
            merged[key]["Action"].update(
                self._normalize_actions(
                    statement["Action"]
                )
            )

        new_statements = []

        for index, statement in enumerate(
            merged.values(),
            start=1,
        ):

            actions = sorted(statement["Action"])

            new_statements.append(
                {
                    "Sid": f"Statement{index:04d}",
                    "Effect": statement["Effect"],
                    "Action": (
                        actions[0]
                        if len(actions) == 1
                        else actions
                    ),
                    "Resource": statement["Resource"],
                }
            )

        document["Statement"] = new_statements

        result = OptimizationResult(
            policy=document
        )

        if len(new_statements) != original_count:

            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Merged identical IAM statements",
                    description=(
                        f"Merged {original_count} statements "
                        f"into {len(new_statements)}."
                    ),
                    before=original_count,
                    after=len(new_statements),
                )
            )

            result.changed = True

        return result

    def _group_key(
        self,
        statement: dict,
    ) -> tuple:
        """
        Statements are grouped only when they have
        exactly the same Effect, Action(s) and Resource(s).
        """

        actions = tuple(
            sorted(
                self._normalize_actions(
                    statement["Action"]
                )
            )
        )

        return (
            statement["Effect"],
            actions,
            self._freeze(statement["Resource"]),
        )

    def _normalize_actions(
        self,
        actions,
    ) -> list[str]:

        if isinstance(actions, str):
            return [actions]

        return sorted(actions)

    def _freeze(
        self,
        value,
    ):

        if isinstance(value, list):
            return tuple(sorted(value))

        return value
