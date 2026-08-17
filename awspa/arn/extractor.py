"""
AWS Permission Analyzer

Base class for all ARN extractors.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from awspa.cloudtrail.event import CloudTrailEvent

from .models import ExtractedResource


class ArnExtractor(ABC):
    """
    Base class for every ARN extractor.

    Each extractor is responsible for resolving one
    AWS resource type from a CloudTrail event.
    """

    #
    # Resource type supported by this extractor.
    #
    resource_type: str = ""

    @abstractmethod
    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ExtractedResource]:
        """
        Extract resources from a CloudTrail event.
        """
        raise NotImplementedError

    # ------------------------------------------------------------------

    @staticmethod
    def unique(
        resources: list[ExtractedResource],
    ) -> list[ExtractedResource]:
        """
        Remove duplicated resources preserving order.
        """

        seen = set()

        unique = []

        for resource in resources:

            if resource.arn in seen:
                continue

            seen.add(resource.arn)

            unique.append(resource)

        return unique
