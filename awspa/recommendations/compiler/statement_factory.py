"""
AWS Permission Analyzer

Creates StatementGroup objects from Action Sets.
"""

from __future__ import annotations

from awspa.resource.models import Resource

from .models import StatementGroup


class StatementFactory:
    """
    Converts

        Action Set
            ↓
        Resources

    into

        StatementGroup
    """

    def build(
        self,
        grouped_actions: dict[
            tuple,
            list[str],
        ],
        resource_lookup: dict[
            str,
            Resource,
        ],
    ) -> list[StatementGroup]:

        statements: list[
            StatementGroup
        ] = []

        for (
            key,
            resource_arns,
        ) in grouped_actions.items():

            effect, wildcard, actions = key

            resources = []

            if not wildcard:

                resources = sorted(
                    (
                        resource_lookup[arn]
                        for arn in sorted(resource_arns)
                    ),
                    key=self._resource_sort_key,
                )

            statement = StatementGroup(
                effect=effect,
                wildcard_only=wildcard,
                resources=resources,
            )

            statement.actions.extend(
                sorted(actions)
            )

            statements.append(
                statement
            )

        return sorted(
            statements,
            key=self._statement_sort_key,
        )

    # ------------------------------------------------------------

    @staticmethod
    def _resource_sort_key(
        resource: Resource,
    ):

        return (
            resource.service,
            resource.resource_type,
            resource.resource_id,
            resource.arn,
        )

    # ------------------------------------------------------------

    @staticmethod
    def _statement_sort_key(
        statement: StatementGroup,
    ):

        return (
            statement.effect,
            statement.wildcard_only,
            tuple(statement.actions),
        )
