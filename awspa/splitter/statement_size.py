"""
Statement size calculation.

Provides a small, testable abstraction for measuring
the serialized size of an IAM recommendation statement.
"""

from __future__ import annotations

from awspa.packer.policy_size_estimator import (
    PolicySizeEstimator,
)
from awspa.recommendations.models import (
    RecommendationStatement,
)


class StatementSize:
    """
    Calculates the serialized size of IAM statements.

    The calculation is delegated to the existing
    PolicySizeEstimator so that packing and splitting
    use exactly the same serialization rules.
    """

    def __init__(
        self,
        estimator: PolicySizeEstimator | None = None,
    ) -> None:
        self._estimator = (
            estimator or PolicySizeEstimator()
        )

    def calculate(
        self,
        statement: RecommendationStatement,
    ) -> int:
        """
        Return the serialized size of a statement.
        """
        return self._estimator.estimate_statement(
            statement
        )

    def fits(
        self,
        statement: RecommendationStatement,
        max_size: int,
    ) -> bool:
        """
        Return True when the statement fits the limit.
        """
        return self.calculate(statement) <= max_size
