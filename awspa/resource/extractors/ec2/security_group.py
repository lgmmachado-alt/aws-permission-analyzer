from awspa.arn import EC2Arn
from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor
from awspa.resource.extractors.ec2.parser import EC2ParameterParser


class SecurityGroupExtractor(BaseExtractor):

    service = "ec2"

    resource_type = "security-group"

    events = {
        "RunInstances",
        "CreateSecurityGroup",
        "DeleteSecurityGroup",
        "AuthorizeSecurityGroupIngress",
        "AuthorizeSecurityGroupEgress",
        "RevokeSecurityGroupIngress",
        "RevokeSecurityGroupEgress",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        groups = EC2ParameterParser.single(
            event,
            "groupId",
        )

        if not groups:
            groups = EC2ParameterParser.list(
                event,
                "groupSet",
                "groupId",
            )

        return [
            Resource(
                service=self.service,
                resource_type=self.resource_type,
                resource_id=sg,
                arn=EC2Arn.security_group(
                    event.aws_region,
                    event.account_id,
                    sg,
                ),
            )
            for sg in groups
        ]
