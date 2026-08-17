"""
Policy Packer.
"""

from __future__ import annotations

from awspa.packer.constants import (
    DEFAULT_POLICY_SIZE,
)
from awspa.packer.first_fit_decreasing import (
    FirstFitDecreasing,
)
from awspa.packer.models import (
    PackedPolicy,
    PackingContext,
    PackingResult,
)
from awspa.packer.policy_size_estimator import (
    PolicySizeEstimator,
)
from awspa.recommendations.models import (
    RecommendationPolicy,
)
from awspa.splitter.statement_splitter import (
    StatementSplitter,
)


class PolicyPacker:
    """
    Packs IAM statements into multiple AWS-compatible policies.
    """

    def __init__(
        self,
        max_policy_size: int = DEFAULT_POLICY_SIZE,
        statement_splitter: StatementSplitter | None = None,
    ) -> None:

        self._estimator = PolicySizeEstimator()

        self._max_policy_size = max_policy_size

        self._statement_splitter = (
            statement_splitter
            or StatementSplitter(
                max_size=max_policy_size,
            )
        )

        self._algorithm = FirstFitDecreasing(
            estimator=self._estimator,
            max_policy_size=max_policy_size,
        )

    def pack(
        self,
        identity: str | PackingContext,
        account_id: str | RecommendationPolicy,
        policy: RecommendationPolicy | None = None,
        profile: str = "",
        days: int = 0,
    ) -> PackingResult:
        """
        Pack a recommendation policy.

        Supports both the legacy public interface:

            pack(
                identity="user",
                account_id="123456789012",
                policy=policy,
            )

        and the context-based interface:

            pack(
                context,
                policy,
            )
        """

        #
        # Context-based call:
        #
        # pack(context, policy)
        #
        if isinstance(identity, PackingContext):

            context = identity

            if not isinstance(
                account_id,
                RecommendationPolicy,
            ):
                raise TypeError(
                    "Expected RecommendationPolicy "
                    "as second argument."
                )

            recommendation = account_id

        #
        # Legacy/public call:
        #
        # pack(identity, account_id, policy)
        #
        else:

            if policy is None:
                raise TypeError(
                    "Missing required policy argument."
                )

            context = PackingContext(
                profile=profile,
                identity=identity,
                account_id=account_id,
                days=days,
                max_policy_size=self._max_policy_size,
            )

            recommendation = policy

        #
        # Split oversized statements before packing.
        #
        statements = []

        for statement in recommendation.statements:

            statements.extend(
                self._statement_splitter.split(
                    statement
                )
            )

        #
        # Build normalized recommendation.
        #
        normalized = RecommendationPolicy(
            version=recommendation.version,
            statements=statements,
        )

        #
        # Pack statements.
        #
        bins = self._algorithm.pack(
            normalized.statements
        )

        #
        # Build result.
        #
        result = PackingResult(
            context=context,
        )

        for index, policy_bin in enumerate(
            bins,
            start=1,
        ):

            result.policies.append(
                PackedPolicy(
                    index=index,
                    policy=policy_bin.policy,
                    size=policy_bin.size,
                )
            )

        return result
