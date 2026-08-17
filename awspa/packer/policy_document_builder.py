"""
IAM Policy Document Builder.
"""

from __future__ import annotations

from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationStatement,
)


class PolicyDocumentBuilder:
    """
    Converts RecommendationPolicy into an IAM Policy document.
    """

    def build(
        self,
        policy: RecommendationPolicy,
    ) -> dict:

        return {
            "Version": "2012-10-17",
            "Statement": [
                self._statement(statement)
                for statement in policy.statements
            ],
        }

    @staticmethod
    def _statement(
        statement: RecommendationStatement,
    ) -> dict:

        resources = sorted(
            resource.arn
            for resource in statement.resources
        )

        return {
            "Effect": statement.effect,
            "Action": (
                statement.actions[0]
                if len(statement.actions) == 1
                else sorted(statement.actions)
            ),
            "Resource": (
                resources[0]
                if len(resources) == 1
                else resources
            ),
        }
