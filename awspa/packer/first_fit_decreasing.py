"""
First Fit Decreasing Policy Packing.
"""

from __future__ import annotations

from awspa.packer.constants import (
    DEFAULT_POLICY_SIZE,
)
from awspa.packer.policy_bin import PolicyBin
from awspa.packer.policy_size_estimator import (
    PolicySizeEstimator,
)
from awspa.recommendations.models import (
    RecommendationStatement,
)


class FirstFitDecreasing:
    """
    Packs IAM statements into the minimum practical
    number of IAM policies.
    """

    def __init__(
        self,
        estimator: PolicySizeEstimator,
        max_policy_size: int = DEFAULT_POLICY_SIZE,
    ) -> None:

        self._estimator = estimator
        self._max_policy_size = max_policy_size

    def pack(
        self,
        statements: list[RecommendationStatement],
    ) -> list[PolicyBin]:

        ordered = sorted(
            statements,
            key=self._statement_size,
            reverse=True,
        )

        bins: list[PolicyBin] = []

        for statement in ordered:

            placed = False

            for policy in bins:

                if policy.can_fit(statement):

                    policy.add(statement)

                    placed = True

                    break

            if placed:
                continue

            policy = PolicyBin(
                estimator=self._estimator,
                max_size=self._max_policy_size,
            )

            policy.add(statement)

            bins.append(policy)

        return bins

    def _statement_size(
        self,
        statement: RecommendationStatement,
    ) -> int:

        return self._estimator.estimate_statement(
            statement
        )
