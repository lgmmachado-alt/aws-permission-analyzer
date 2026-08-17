"""
Policy Packer models.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from awspa.packer.constants import (
    DEFAULT_POLICY_SIZE,
)
from awspa.recommendations.models import (
    RecommendationPolicy,
)


@dataclass(slots=True)
class PackedPolicy:
    """
    A generated IAM policy.
    """

    index: int

    policy: RecommendationPolicy

    size: int = 0

    filename: str = ""

    @property
    def statement_count(self) -> int:
        """
        Number of statements.
        """
        return len(
            self.policy.statements
        )


@dataclass(slots=True)
class PackingContext:
    """
    Packing execution context.
    """

    profile: str

    identity: str

    account_id: str

    days: int

    max_policy_size: int = DEFAULT_POLICY_SIZE


@dataclass(slots=True)
class PackingResult:
    """
    Result produced by the PolicyPacker.
    """

    context: PackingContext

    policies: list[PackedPolicy] = field(
        default_factory=list,
    )

    @property
    def count(self) -> int:
        """
        Number of generated policies.
        """
        return len(self.policies)

    @property
    def total_size(self) -> int:
        """
        Sum of every generated policy size.
        """
        return sum(
            policy.size
            for policy in self.policies
        )

    @property
    def total_statements(self) -> int:
        """
        Total number of statements.
        """
        return sum(
            policy.statement_count
            for policy in self.policies
        )
