from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.arn.builders.s3 import object as build_s3_object


class S3ObjectExtractor(BaseExtractor):
    """
    Extracts S3 objects from CloudTrail events.
    """

    service = "s3"

    resource_type = "object"

    events = {
        "GetObject",
        "PutObject",
        "DeleteObject",
        "CopyObject",
        "RestoreObject",
        "HeadObject",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        params = event.request_parameters or {}

        bucket = (
            params.get("bucketName")
            or params.get("Bucket")
        )

        key = (
            params.get("key")
            or params.get("Key")
        )

        if not bucket or not key:
            return []

        arn = build_s3_object(
            region=event.aws_region,
            account_id=event.account_id,
            identifier=f"{bucket}/{key}",
        )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                arn=arn,
            )
        ]
