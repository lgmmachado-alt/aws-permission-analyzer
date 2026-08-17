"""
AWS Permission Analyzer

Recommendation Builder.
"""

from __future__ import annotations

from awspa.recommendations.compiler.models import StatementGroup
from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationResource,
    RecommendationStatement,
)


class RecommendationBuilder:
    """
    Converte StatementGroups em RecommendationPolicy.
    """

    # ------------------------------------------------------------------

    def build(
        self,
        statements: list[StatementGroup],
    ) -> RecommendationPolicy:

        policy = RecommendationPolicy()

        for statement in statements:

            policy.statements.append(
                self._build_statement(statement)
            )

        return policy

    # ------------------------------------------------------------------

    def _build_statement(
        self,
        statement: StatementGroup,
    ) -> RecommendationStatement:

        recommendation = RecommendationStatement(
            effect=statement.effect,
            actions=sorted(statement.actions),
            wildcard_only=statement.wildcard_only,
        )

        recommendation.resources.extend(
            self._build_resources(statement)
        )

        return recommendation

    # ------------------------------------------------------------------

    @staticmethod
    def _build_resources(
        statement: StatementGroup,
    ) -> list[RecommendationResource]:

        resources: list[
            RecommendationResource
        ] = []

        for resource in statement.resources:

            resources.append(
                RecommendationResource(
                    service=resource.service,
                    resource_type=resource.resource_type,
                    resource_id=resource.resource_id,
                    arn=resource.arn,
                )
            )

        return resources
