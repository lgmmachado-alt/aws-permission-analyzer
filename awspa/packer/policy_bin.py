"""
Policy Bin.

Represents a single IAM policy being packed.
"""

from __future__ import annotations

from awspa.packer.constants import (
    DEFAULT_POLICY_SIZE,
)
from awspa.packer.policy_size_estimator import (
    PolicySizeEstimator,
)
from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationStatement,
)


class PolicyBin:
    """
    Represents a single IAM policy under construction.
    """

    def __init__(
        self,
        estimator: PolicySizeEstimator,
        max_size: int = DEFAULT_POLICY_SIZE,
    ) -> None:

        self._estimator = estimator
        self._max_size = max_size

        self._policy = RecommendationPolicy()

        self._size = self._estimator.estimate(
            self._policy
        )

    @property
    def policy(self) -> RecommendationPolicy:
        """
        Current policy.
        """
        return self._policy

    @property
    def size(self) -> int:
        """
        Current serialized size.
        """
        return self._size

    @property
    def remaining(self) -> int:
        """
        Remaining capacity.
        """
        return self._max_size - self._size

    @property
    def statement_count(self) -> int:
        """
        Number of statements.
        """
        return len(self._policy.statements)

    def can_fit(
        self,
        statement: RecommendationStatement,
    ) -> bool:
        """
        Returns True if the statement fits in this policy.
        """

        candidate = RecommendationPolicy()

        candidate.statements.extend(
            self._policy.statements
        )

        candidate.statements.append(
            statement
        )

        size = self._estimator.estimate(
            candidate
        )

        return size <= self._max_size

    def add(
        self,
        statement: RecommendationStatement,
    ) -> None:
        """
        Adds a statement to the policy.
        """

        if not self.can_fit(statement):

            raise ValueError(
                "Statement exceeds maximum policy size."
            )

        self._policy.statements.append(
            statement
        )

        self._size = self._estimator.estimate(
            self._policy
        )

    def __len__(self) -> int:
        return self.statement_count

    def __repr__(self) -> str:
        return (
            f"PolicyBin("
            f"statements={self.statement_count}, "
            f"size={self.size})"
        )
