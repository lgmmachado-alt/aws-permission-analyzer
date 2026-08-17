from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor


class KMSKeyExtractor(BaseExtractor):
    """
    Extracts KMS Keys from CloudTrail events.
    """

    service = "kms"

    resource_type = "key"

    events = {
        "Decrypt",
        "Encrypt",
        "GenerateDataKey",
        "GenerateDataKeyWithoutPlaintext",
        "DescribeKey",
        "GetKeyPolicy",
        "PutKeyPolicy",
        "EnableKey",
        "DisableKey",
        "ScheduleKeyDeletion",
        "CancelKeyDeletion",
        "CreateGrant",
        "RetireGrant",
        "RevokeGrant",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        resources = []

        for resource in event.raw_event.get("resources", []):

            if resource.get("type") != "AWS::KMS::Key":
                continue

            arn = resource.get("ARN")

            if not arn:
                continue

            resources.append(
                Resource(
                    service=self.service,
                    resource_type=self.resource_type,
                    arn=arn,
                )
            )

        return resources
