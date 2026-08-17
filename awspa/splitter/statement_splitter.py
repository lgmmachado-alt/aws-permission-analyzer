"""
IAM recommendation statement splitter.
"""

from __future__ import annotations

from awspa.recommendations.models import (
    RecommendationResource,
    RecommendationStatement,
)
from awspa.splitter.resource_splitter import (
    ResourceSplitter,
)
from awspa.splitter.statement_size import (
    StatementSize,
)
from awspa.packer.constants import (
    DEFAULT_POLICY_SIZE,
)


class StatementSplitter:
    """
    Splits oversized recommendation statements.

    The splitter preserves the statement effect, actions and
    wildcard behavior while partitioning resources into
    smaller statements.
    """

    def __init__(
        self,
        statement_size: StatementSize | None = None,
        resource_splitter: ResourceSplitter | None = None,
        max_size: int = DEFAULT_POLICY_SIZE,
    ) -> None:

        self._size = (
            statement_size or StatementSize()
        )

        self._resources = (
            resource_splitter
            or ResourceSplitter()
        )

        self._max_size = max_size

    def split(
        self,
        statement: RecommendationStatement,
    ) -> list[RecommendationStatement]:
        """
        Split a statement until every resulting statement
        fits within the configured size.
        """

        if self._size.fits(
            statement,
            self._max_size,
        ):
            return [statement]

        if statement.wildcard_only:
            raise ValueError(
                "Statement exceeds the maximum policy size "
                "and cannot be split because it uses "
                "wildcard resources."
            )

        if not statement.resources:
            raise ValueError(
                "Statement exceeds the maximum policy size "
                "but contains no resources to split."
            )

        pending = [statement]
        result: list[RecommendationStatement] = []

        while pending:

            current = pending.pop()

            if self._size.fits(
                current,
                self._max_size,
            ):
                result.append(current)
                continue

            if len(current.resources) <= 1:
                raise ValueError(
                    "A single resource statement exceeds "
                    "the maximum policy size."
                )

            first, second = (
                self._resources.split_evenly(
                    self._resource_arns(
                        current.resources
                    )
                )
            )

            first_resources = (
                self._resources_by_arn(
                    current.resources,
                    first,
                )
            )

            second_resources = (
                self._resources_by_arn(
                    current.resources,
                    second,
                )
            )

            pending.append(
                self._create_statement(
                    current,
                    second_resources,
                )
            )

            pending.append(
                self._create_statement(
                    current,
                    first_resources,
                )
            )

        return result

    @staticmethod
    def _resource_arns(
        resources: list[RecommendationResource],
    ) -> list[str]:
        """
        Extract resource ARNs while preserving order.
        """

        return [
            resource.arn
            for resource in resources
        ]

    @staticmethod
    def _resources_by_arn(
        resources: list[RecommendationResource],
        arns: list[str],
    ) -> list[RecommendationResource]:
        """
        Rebuild resources from the original objects.

        This preserves all resource metadata.
        """

        allowed = set(arns)

        return [
            resource
            for resource in resources
            if resource.arn in allowed
        ]

    @staticmethod
    def _create_statement(
        source: RecommendationStatement,
        resources: list[RecommendationResource],
    ) -> RecommendationStatement:
        """
        Create a statement preserving its semantics.
        """

        return RecommendationStatement(
            effect=source.effect,
            actions=list(source.actions),
            resources=list(resources),
            wildcard_only=source.wildcard_only,
        )
