"""
AWS Permission Analyzer

ARN Resolver.

Coordinates ARN extraction from CloudTrail events.
"""

from __future__ import annotations

from awspa.cloudtrail.event import CloudTrailEvent

from .models import ExtractedResource
from .registry import ArnRegistry


class ArnResolver:
    """
    Coordinates ARN extraction.

    The resolver does not know anything about EC2,
    IAM, S3 or any AWS service.

    It only delegates extraction to the registered
    extractor responsible for each resource type.
    """

    def __init__(
        self,
        registry: ArnRegistry,
    ) -> None:

        self._registry = registry

    # ------------------------------------------------------------------

    def resolve(
        self,
        event: CloudTrailEvent,
        resource_types: list[str],
    ) -> list[ExtractedResource]:
        """
        Resolve every resource used by an event.

        Args:

            event:
                CloudTrail event.

            resource_types:
                Resource types defined in actions.json.

        Returns:

            List of extracted resources.
        """

        resources: list[ExtractedResource] = []

        for resource_type in resource_types:

            extractor = self._registry.get(
                resource_type
            )

            #
            # No extractor available.
            #
            if extractor is None:
                continue

            resources.extend(
                extractor.extract(event)
            )

        #
        # Remove duplicated ARNs.
        #
        unique = {}

        for resource in resources:

            unique[resource.arn] = resource

        return list(unique.values())
