from __future__ import annotations

from collections import defaultdict

from awspa.permission_models import PermissionResult
from awspa.resource.action_metadata import supports_resource

from .models import LeastPrivilegeStatement

print(">>> USING:", __file__)


class StatementBuilder:
    """
    Builds IAM Statements from PermissionResults.
    """

    def build_many(
        self,
        results: list[PermissionResult],
    ) -> list[LeastPrivilegeStatement]:

        grouped: dict[
            tuple[str, tuple[str, ...]],
            set[str],
        ] = defaultdict(set)

        for result in results:

            if not result.used:
                continue

            #
            # Recursos
            #
            if supports_resource(result.action):

                resources = sorted(
                    {
                        resource.arn
                        for resource in result.resources
                        if resource.arn
                    }
                )

                if not resources:
                    resources = ["*"]

            else:

                resources = ["*"]

            #
            # Ações observadas
            #
            actions = (
                sorted(set(result.observed_actions))
                if getattr(result, "observed_actions", None)
                else [result.action]
            )

            #
            # Cada ação gera sua própria entrada.
            #
            for action in actions:

                key = (
                    action,
                    tuple(resources),
                )

                grouped[key].add(action)

        statements: list[LeastPrivilegeStatement] = []

        for (action, resources), actions in sorted(grouped.items()):

            statements.append(

                LeastPrivilegeStatement(

                    actions=sorted(actions),

                    resources=list(resources),

                )

            )

        statements.sort(

            key=lambda statement: (

                statement.actions[0],
                statement.resources[0],

            )

        )

        return statements
