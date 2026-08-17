"""
AWS Permission Analyzer

Resource Knowledge Base.
"""

from __future__ import annotations

from awspa.knowledge.models import ResourceMetadata


EC2_RESOURCES = {

    "instance":

        ResourceMetadata(

            service="ec2",

            resource_type="instance",

            arn_pattern="arn:aws:ec2:{region}:{account}:instance/{id}",

        ),

    "image":

        ResourceMetadata(

            service="ec2",

            resource_type="image",

            arn_pattern="arn:aws:ec2:{region}::image/{id}",

        ),
    "elastic-ip":

        ResourceMetadata(

            service="ec2",

            resource_type="elastic-ip",

            arn_pattern="arn:aws:ec2:{region}:{account}:elastic-ip/{id}",

        ),

    "volume":

        ResourceMetadata(

            service="ec2",

            resource_type="volume",

            arn_pattern="arn:aws:ec2:{region}:{account}:volume/{id}",

        ),

    "snapshot":

        ResourceMetadata(

            service="ec2",

            resource_type="snapshot",

            arn_pattern="arn:aws:ec2:{region}::snapshot/{id}",

        ),

    "subnet":

        ResourceMetadata(

            service="ec2",

            resource_type="subnet",

            arn_pattern="arn:aws:ec2:{region}:{account}:subnet/{id}",

        ),

    "vpc":

        ResourceMetadata(

            service="ec2",

            resource_type="vpc",

            arn_pattern="arn:aws:ec2:{region}:{account}:vpc/{id}",

        ),

    "security-group":

        ResourceMetadata(

            service="ec2",

            resource_type="security-group",

            arn_pattern="arn:aws:ec2:{region}:{account}:security-group/{id}",

        ),

    "network-interface":

        ResourceMetadata(

            service="ec2",

            resource_type="network-interface",

            arn_pattern="arn:aws:ec2:{region}:{account}:network-interface/{id}",

        ),

}
