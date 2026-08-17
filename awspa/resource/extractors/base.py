from abc import ABC, abstractmethod

from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource


class BaseExtractor(ABC):
    """
    Base class for all AWS resource extractors.
    """

    # AWS service (ec2, iam, s3, ...)
    service: str

    # Resource type (instance, subnet, role, bucket, ...)
    resource_type: str

    # Supported CloudTrail events.
    # Empty set means "accept any event".
    events: set[str] = set()

    @abstractmethod
    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:
        """
        Extract resources from a CloudTrail event.
        """
        raise NotImplementedError
