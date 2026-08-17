from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor


class EC2Extractor(BaseExtractor):

    @property
    def service(self) -> str:
        return "ec2"

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        params = event.request_parameters or {}

        resources: list[Resource] = []

        region = event.aws_region
        account = event.account_id

        #
        # InstanceId
        #
        instance = params.get("instanceId")

        if instance:

            resources.append(
                Resource(
                    service="ec2",
                    resource_type="instance",
                    arn=f"arn:aws:ec2:{region}:{account}:instance/{instance}",
                )
            )

        #
        # Security Groups
        #
        groups = params.get("groupId")

        if groups:

            if not isinstance(groups, list):
                groups = [groups]

            for group in groups:

                resources.append(
                    Resource(
                        service="ec2",
                        resource_type="security-group",
                        arn=f"arn:aws:ec2:{region}:{account}:security-group/{group}",
                    )
                )

        #
        # Subnet
        #
        subnet = params.get("subnetId")

        if subnet:

            resources.append(
                Resource(
                    service="ec2",
                    resource_type="subnet",
                    arn=f"arn:aws:ec2:{region}:{account}:subnet/{subnet}",
                )
            )

        return resources
