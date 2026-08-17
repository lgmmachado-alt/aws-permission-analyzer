from __future__ import annotations

from collections.abc import Iterable

from awspa.core.permission_analysis import PermissionAnalysis


class UsageEngine:
    """
    Enriches PermissionAnalysis with usage statistics.

    This engine performs NO recommendations.
    It only extracts facts from observed events.
    """

    def analyze(
        self,
        analyses: Iterable[PermissionAnalysis],
    ) -> list[PermissionAnalysis]:

        for analysis in analyses:

            days = set()
            services = set()
            resources = set()

            for observed in analysis.actions:

                event = observed.event

                if event.event_time:
                    days.add(event.event_time.date())

                if event.event_source:
                    services.add(event.event_source)

                for resource in observed.resources:
                    resources.add(resource.arn)

            analysis.distinct_days = len(days)
            analysis.resource_count = len(resources)
            analysis.services = services

        return list(analyses)
