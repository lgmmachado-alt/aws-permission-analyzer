from awspa.arn import EC2Arn
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.resource.extractors.ec2.parser import EC2ParameterParser


class VpcExtractor(BaseExtractor):

    service = "ec2"

    resource_type = "vpc"

    events = {
        "CreateVpc",
        "DeleteVpc",
        "RunInstances",
        "CreateSubnet",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        vpc_ids = EC2ParameterParser.single(
            event,
            "vpcId",
        )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                resource_id=vpc_id,
                arn=EC2Arn.vpc(
                    event.aws_region,
                    event.account_id,
                    vpc_id,
                ),
            )
            for vpc_id in vpc_ids
        ]
