from __future__ import annotations

from collections.abc import Iterable

from awspa.analysis.resource_classifier import ResourceClassifier
from awspa.core.permission_analysis import PermissionAnalysis
from awspa.core.resource import Resource


class ResourceEngine:
    """
    Builds ResourceAnalysis from observed resources.

    This engine collects facts only.
    """

    def analyze(
        self,
        analyses: Iterable[PermissionAnalysis],
    ) -> list[PermissionAnalysis]:

        for analysis in analyses:

            unique: dict[str, Resource] = {}

            for observation in analysis.observations:
                for resource in observation.resources:
                    unique.setdefault(resource.arn, resource)

            ra = analysis.resource_analysis

            ra.resources = sorted(
                unique.values(),
                key=lambda r: r.arn,
            )

            ra.resource_count = len(ra.resources)

            ra.services.clear()
            ra.resource_types.clear()
            ra.regions.clear()
            ra.accounts.clear()

            for resource in ra.resources:

                service = ResourceClassifier.service(resource)
                if service:
                    ra.services.add(service)

                resource_type = ResourceClassifier.resource_type(resource)
                if resource_type:
                    ra.resource_types.add(resource_type)

                region = ResourceClassifier.region(resource)
                if region:
                    ra.regions.add(region)

                account = ResourceClassifier.account(resource)
                if account:
                    ra.accounts.add(account)

            #
            # Facts only.
            # Decision engines will use these later.
            #

            ra.wildcard_candidate = (
                ra.resource_count > 25
                and len(ra.resource_types) == 1
            )

            ra.prefix_candidate = (
                ra.resource_count > 5
                and len(ra.resource_types) == 1
            )

        return list(analyses)
