from __future__ import annotations

from awspa.engine.arn.base import ArnResolver
from awspa.models import ResourceReference


EC2_PATTERNS = {

    "instance":
        "arn:aws:ec2:{region}:{account}:instance/{id}",

    "image":
        "arn:aws:ec2:{region}::image/{id}",

    "volume":
        "arn:aws:ec2:{region}:{account}:volume/{id}",

    "snapshot":
        "arn:aws:ec2:{region}::snapshot/{id}",

    "subnet":
        "arn:aws:ec2:{region}:{account}:subnet/{id}",

    "vpc":
        "arn:aws:ec2:{region}:{account}:vpc/{id}",

    "security-group":
        "arn:aws:ec2:{region}:{account}:security-group/{id}",

    "network-interface":
        "arn:aws:ec2:{region}:{account}:network-interface/{id}",

}


class EC2ArnResolver(ArnResolver):

    def supports(
        self,
        resource: ResourceReference,
    ) -> bool:

        return (
            resource.service == "ec2"
            and resource.resource_type in EC2_PATTERNS
        )

    def resolve(
        self,
        resource: ResourceReference,
    ) -> str:

        pattern = EC2_PATTERNS[
            resource.resource_type
        ]

        return pattern.format(

            region=resource.region,

            account=resource.account,

            id=resource.resource_id,

        )
