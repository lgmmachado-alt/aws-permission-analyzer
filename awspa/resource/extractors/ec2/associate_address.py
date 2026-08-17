from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource
from awspa.resource.extractors.base import BaseExtractor


class AssociateAddressExtractor(BaseExtractor):
    """
    Extracts resources from EC2 AssociateAddress events.
    """

    service = "ec2"

    resource_type = "elastic-ip"

    events = {
        "AssociateAddress",
    }

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        params = event.request_parameters or {}

        resources: list[Resource] = []

        region = event.aws_region
        account = event.account_id

        #
        # Elastic IP Allocation
        #
        allocation_id = params.get("allocationId")

        if allocation_id:

            resources.append(
                Resource(
                    service="ec2",
                    resource_type="elastic-ip",
                    resource_id=allocation_id,
                    arn=(
                        f"arn:aws:ec2:{region}:{account}:"
                        f"elastic-ip/{allocation_id}"
                    ),
                )
            )

        #
        # Network Interface
        #
        eni = params.get("networkInterfaceId")

        if eni:

            resources.append(
                Resource(
                    service="ec2",
                    resource_type="network-interface",
                    resource_id=eni,
                    arn=(
                        f"arn:aws:ec2:{region}:{account}:"
                        f"network-interface/{eni}"
                    ),
                )
            )

        return resources
