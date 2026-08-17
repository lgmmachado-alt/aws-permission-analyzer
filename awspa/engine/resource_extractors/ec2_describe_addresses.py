from __future__ import annotations

from awspa.models import (
    CloudTrailEvent,
    ResourceReference,
)

from .base import ResourceExtractor


class EC2DescribeAddressesExtractor(ResourceExtractor):
    """
    Extrai Elastic IPs utilizados em chamadas
    DescribeAddresses.
    """

    def supports(
        self,
        event: CloudTrailEvent,
    ) -> bool:

        service = event.event_source.split(".", 1)[0]

        return (
            service == "ec2"
            and event.event_name == "DescribeAddresses"
        )

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:

        request = event.raw_event.get(
            "requestParameters",
            {},
        )

        filters = (
            request.get(
                "filterSet",
                {},
            ).get(
                "items",
                [],
            )
        )

        resources: list[ResourceReference] = []

        for item in filters:

            if item.get("name") != "public-ip":
                continue

            values = (
                item.get(
                    "valueSet",
                    {},
                ).get(
                    "items",
                    [],
                )
            )

            for value in values:

                ip = value.get("value")

                if not ip:
                    continue

                resources.append(

                    ResourceReference(

                        arn="",

                        service="ec2",

                        resource_type="elastic-ip",

                        resource_id=ip,

                        account=event.account_id,

                        region=event.aws_region or "",

                    )

                )

        return resources
