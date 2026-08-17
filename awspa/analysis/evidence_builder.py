from __future__ import annotations

from collections.abc import Iterable

from awspa.core.observed_action import ObservedAction
from awspa.core.permission_analysis import PermissionAnalysis


class EvidenceBuilder:
    """
    Builds PermissionAnalysis objects from observed actions.

    This class performs no analysis.
    It only consolidates CloudTrail evidence.
    """

    def build(
        self,
        actions: Iterable[ObservedAction],
    ) -> list[PermissionAnalysis]:

        analyses: dict[str, PermissionAnalysis] = {}

        for observed in actions:

            permission = observed.action

            analysis = analyses.get(permission)

            if analysis is None:

                analysis = PermissionAnalysis(
                    permission=permission,
                )

                analyses[permission] = analysis

            #
            # Raw observations
            #

            analysis.observations.append(observed)

            #
            # Statistics
            #

            analysis.event_count += 1

            event = observed.event

            event_time = event.event_time

            if (
                analysis.first_seen is None
                or event_time < analysis.first_seen
            ):
                analysis.first_seen = event_time

            if (
                analysis.last_seen is None
                or event_time > analysis.last_seen
            ):
                analysis.last_seen = event_time

            #
            # Environment
            #

            if event.event_source:
                analysis.services.add(event.event_source)

            if event.aws_region:
                analysis.regions.add(event.aws_region)

            if event.account_id:
                analysis.accounts.add(event.account_id)

            if event.principal_arn:
                analysis.principals.add(event.principal_arn)

        return sorted(
            analyses.values(),
            key=lambda item: item.permission,
        )
