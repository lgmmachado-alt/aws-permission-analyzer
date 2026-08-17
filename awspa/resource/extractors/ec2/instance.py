from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.arn import EC2Arn
from awspa.resource.extractors.ec2.parser import EC2ParameterParser


class InstanceExtractor(BaseExtractor):
    """
    Extracts EC2 instances from CloudTrail events.
    """

    service = "ec2"

    resource_type = "instance"

    events = {
        "RunInstances",
        "StartInstances",
        "StopInstances",
        "TerminateInstances",
        "RebootInstances",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        instance_ids = EC2ParameterParser.list(
            event,
            "instancesSet",
            "instanceId",
        )

        if not instance_ids:
            instance_ids = EC2ParameterParser.single(
                event,
                "instanceId",
            )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                resource_id=instance_id,
                arn=EC2Arn.instance(
                    event.aws_region,
                    event.account_id,
                    instance_id,
                ),
            )
            for instance_id in instance_ids
        ]
