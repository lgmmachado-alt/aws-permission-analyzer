"""
AWS Permission Analyzer

EC2 Knowledge Base.
"""

from __future__ import annotations

from awspa.knowledge.models import ActionMetadata


EC2_ACTIONS = {

    "DescribeImages":

        ActionMetadata(

            service="ec2",

            action="DescribeImages",

            supports_resource=True,

            resource_type="image",


        ),

    "DescribeInstances":

        ActionMetadata(

            service="ec2",

            action="DescribeInstances",

            supports_resource=True,

            resource_type="instance",


        ),

    "DescribeAddresses":

        ActionMetadata(

            service="ec2",

            action="DescribeAddresses",

            supports_resource=True,

            resource_type="elastic-ip",


        ),

}
