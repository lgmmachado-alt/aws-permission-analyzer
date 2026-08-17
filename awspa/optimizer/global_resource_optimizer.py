"""
AWS Permission Analyzer

Global Resource Optimizer.

Separates actions that require Resource="*"
from actions that can remain resource scoped.
"""

from __future__ import annotations

from copy import deepcopy

from awspa.optimizer.base import Optimizer
from awspa.optimizer.models import (
    OptimizationResult,
    OptimizationSuggestion,
    Severity,
)


class GlobalResourceOptimizer(Optimizer):
    """
    Splits statements containing actions that require
    Resource="*".
    """

    name = "Global Resource Optimizer"

    #
    # Executes after StatementMerger.
    #
    priority = 20

    #
    # AWS actions that cannot be resource scoped.
    #
    GLOBAL_RESOURCE_ACTIONS = {
        "iam:PassRole",
        "iam:CreateServiceLinkedRole",
    }

    # ------------------------------------------------------------------

    def optimize(
        self,
        policy: dict,
    ) -> OptimizationResult:

        document = deepcopy(policy)

        result = OptimizationResult(
            policy=document,
        )

        original_count = len(
            document.get(
                "Statement",
                [],
            )
        )

        optimized: list[dict] = []
        split_count = 0

        for statement in document.get(
            "Statement",
            [],
        ):

            split = self._split_statement(
                statement
            )

            if len(split) > 1:
                split_count += 1

            optimized.extend(split)

        #
        # Renumber SIDs
        #
        for index, statement in enumerate(
            optimized,
            start=1,
        ):
            statement["Sid"] = (
                f"Statement{index:04d}"
            )

        document["Statement"] = optimized

        if split_count:

            result.add(
                OptimizationSuggestion(
                    optimizer=self.name,
                    title="Separated global resource actions",
                    description=(
                        f"Split {split_count} statement(s) "
                        "containing global-resource actions."
                    ),
                    severity=Severity.INFO,
                    before=original_count,
                    after=len(optimized),
                )
            )

        return result

    # ------------------------------------------------------------------

    def _split_statement(
        self,
        statement: dict,
    ) -> list[dict]:

        actions = statement.get(
            "Action",
            [],
        )

        if isinstance(actions, str):
            actions = [actions]

        global_actions: list[str] = []
        scoped_actions: list[str] = []

        for action in actions:

            if (
                action
                in self.GLOBAL_RESOURCE_ACTIONS
            ):
                global_actions.append(action)
            else:
                scoped_actions.append(action)

        #
        # Nothing to split.
        #
        if (
            not global_actions
            or not scoped_actions
        ):
            return [statement]

        statements: list[dict] = []

        #
        # Resource scoped statement.
        #
        scoped = deepcopy(statement)

        scoped["Action"] = (
            scoped_actions[0]
            if len(scoped_actions) == 1
            else sorted(scoped_actions)
        )

        statements.append(scoped)

        #
        # Global statement.
        #
        global_stmt = deepcopy(statement)

        global_stmt["Action"] = (
            global_actions[0]
            if len(global_actions) == 1
            else sorted(global_actions)
        )

        global_stmt["Resource"] = "*"

        statements.append(global_stmt)

        return statements
