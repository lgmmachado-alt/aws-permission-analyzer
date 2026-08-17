from __future__ import annotations

from collections import defaultdict

from awspa.policy.statement_group import StatementGroup


class StatementAggregator:
    """
    Builds StatementGroups by grouping actions that share
    exactly the same set of resources.
    """

    def aggregate(
        self,
        action_index: dict[str, set[str]],
    ) -> list[StatementGroup]:

        grouped: dict[
            frozenset[str],
            set[str],
        ] = defaultdict(set)

        for action, resources in action_index.items():

            key = frozenset(resources)

            grouped[key].add(action)

        statements: list[StatementGroup] = []

        for resources, actions in grouped.items():

            statements.append(
                StatementGroup(
                    actions=sorted(actions),
                    resources=sorted(resources),
                )
            )

        return statements
