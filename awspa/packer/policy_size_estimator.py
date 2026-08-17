"""
Policy Size Estimator.
"""

from __future__ import annotations

import json

from awspa.packer.policy_document_builder import (
    PolicyDocumentBuilder,
)
from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationStatement,
)


class PolicySizeEstimator:
    """
    Estimates the serialized IAM policy size.
    """

    def __init__(self) -> None:

        self._builder = PolicyDocumentBuilder()

    def estimate(
        self,
        policy: RecommendationPolicy,
    ) -> int:
        """
        Estimate a complete policy.
        """

        return self.estimate_document(
            self._builder.build(policy)
        )

    def estimate_statement(
        self,
        statement: RecommendationStatement,
    ) -> int:
        """
        Estimate a single statement.
        """

        policy = RecommendationPolicy()

        policy.statements.append(
            statement
        )

        return self.estimate(policy)

    @staticmethod
    def estimate_document(
        document: dict,
    ) -> int:
        """
        Estimate an already-built IAM document.
        """

        return len(
            json.dumps(
                document,
                separators=(",", ":"),
            )
        )
