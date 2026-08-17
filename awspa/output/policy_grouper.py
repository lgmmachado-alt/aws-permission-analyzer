"""
AWS Permission Analyzer

Policy Grouper.
"""

from __future__ import annotations

from awspa.output.action_resource_normalizer import (
    ActionResourceNormalizer,
)

from awspa.output.models import (
    IAMPolicy,
    IAMStatement,
)


class PolicyGrouper:
    """
    Agrupa Statements por:

        - Effect
        - Resources

    Todas as ações do mesmo conjunto de recursos
    são colocadas no mesmo Statement.
    """

    def __init__(self) -> None:
        self.normalizer = ActionResourceNormalizer()

    # ---------------------------------------------------------

    def group(
        self,
        recommendation,
    ) -> IAMPolicy:

        groups: dict[
            tuple[str, tuple[str, ...]],
            IAMStatement,
        ] = {}

        for recommendation_statement in recommendation.statements:

            resources = sorted(
                {
                    resource.arn
                    for resource in recommendation_statement.resources
                    if resource.arn
                }
            )

            #
            # Compatibilidade:
            # recursos vazios => "*"
            #
            if not resources:
                resources = ["*"]

            key = (
                recommendation_statement.effect,
                tuple(resources),
            )

            if key not in groups:

                statement = IAMStatement(
                    effect=recommendation_statement.effect,
                )

                statement.resources.extend(resources)

                groups[key] = statement

            #
            # V3
            # RecommendationStatement agora possui
            # actions: list[str]
            #
            groups[key].actions.extend(
                recommendation_statement.actions
            )

        policy = IAMPolicy()

        for statement in groups.values():

            statement.actions = sorted(
                set(statement.actions)
            )

            statement.resources = sorted(
                set(statement.resources)
            )

            statement = self.normalizer.normalize(
                statement
            )

            policy.statements.append(statement)

        return policy
