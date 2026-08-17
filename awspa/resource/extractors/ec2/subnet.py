from awspa.arn import EC2Arn
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.resource.extractors.ec2.parser import EC2ParameterParser


class SubnetExtractor(BaseExtractor):
    """
    Extracts EC2 subnets from CloudTrail events.
    """

    service = "ec2"

    resource_type = "subnet"

    events = {
        "RunInstances",
        "CreateSubnet",
        "DeleteSubnet",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        subnet_ids = EC2ParameterParser.single(
            event,
            "subnetId",
        )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                resource_id=subnet_id,
                arn=EC2Arn.subnet(
                    event.aws_region,
                    event.account_id,
                    subnet_id,
                ),
            )
            for subnet_id in subnet_ids
        ]