from __future__ import annotations

from collections import defaultdict

from awspa.core.permission_analysis import PermissionAnalysis


class ActionResourceIndex:
    """
    Builds an index:

        Action -> ARN set

    The index is later consumed by StatementAggregator.
    """

    def build(
        self,
        analyses: list[PermissionAnalysis],
    ) -> dict[str, set[str]]:

        index: dict[str, set[str]] = defaultdict(set)

        for analysis in analyses:

            resources = analysis.resource_analysis.resources

            if not resources:
                index[analysis.permission].add("*")
                continue

            index[analysis.permission].update(
                resource.arn
                for resource in resources
            )

        return dict(index)
