from awspa.arn import EC2Arn
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.resource.extractors.ec2.parser import EC2ParameterParser


class ImageExtractor(BaseExtractor):
    """
    Extracts EC2 images from CloudTrail events.
    """

    service = "ec2"

    resource_type = "image"

    events = {
        "DescribeImages",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        image_ids = EC2ParameterParser.list(
            event,
            "imagesSet",
            "imageId",
        )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                resource_id=image_id,
                arn=EC2Arn.image(
                    event.aws_region,
                    event.account_id,
                    image_id,
                ),
            )
            for image_id in image_ids
        ]
