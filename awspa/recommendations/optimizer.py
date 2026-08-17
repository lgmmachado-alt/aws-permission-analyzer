"""
AWS Permission Analyzer

Recommendation Policy Optimizer.
"""

from __future__ import annotations

from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationStatement,
)


class PolicyOptimizer:
    """
    Normaliza uma RecommendationPolicy.

    Responsabilidades:

    - remover Actions duplicadas
    - remover Resources duplicados
    - ordenar Actions
    - ordenar Resources
    - remover Statements vazios
    - ordenar Statements
    """

    # ------------------------------------------------------------------

    def optimize(
        self,
        policy: RecommendationPolicy,
    ) -> RecommendationPolicy:

        optimized = []

        for statement in policy.statements:

            self._normalize_statement(
                statement
            )

            if not statement.actions:
                continue

            optimized.append(
                statement
            )

        policy.statements = sorted(
            optimized,
            key=self._statement_sort_key,
        )

        return policy

    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_statement(
        statement: RecommendationStatement,
    ) -> None:

        #
        # Actions
        #
        statement.actions = sorted(
            set(statement.actions)
        )

        #
        # Resources
        #
        unique = {}

        for resource in statement.resources:

            unique[resource.arn] = resource

        statement.resources = sorted(
            unique.values(),
            key=lambda resource: (
                resource.service,
                resource.resource_type,
                resource.arn,
                resource.resource_id,
            ),
        )

    # ------------------------------------------------------------------

    @staticmethod
    def _statement_sort_key(
        statement: RecommendationStatement,
    ):

        return (
            statement.effect,
            tuple(statement.actions),
            tuple(
                resource.arn
                for resource in statement.resources
            ),
            statement.wildcard_only,
        )
