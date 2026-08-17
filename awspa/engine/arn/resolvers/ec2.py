from __future__ import annotations

from awspa.engine.arn.base import ArnResolver
from awspa.knowledge.registry import KnowledgeRegistry
from awspa.models import ResourceReference


class EC2ArnResolver(ArnResolver):
    """
    Resolves EC2 resource ARNs using the Knowledge Registry.
    """

    def __init__(self):

        self._registry = KnowledgeRegistry()

    def supports(
        self,
        resource: ResourceReference,
    ) -> bool:

        return (
            resource.service == "ec2"
            and self._registry.resource(
                "ec2",
                resource.resource_type,
            )
            is not None
        )

    def resolve(
        self,
        resource: ResourceReference,
    ) -> str:

        metadata = self._registry.resource(
            "ec2",
            resource.resource_type,
        )

        if metadata is None:

            raise ValueError(
                f"Unsupported EC2 resource type: {resource.resource_type}"
            )

        return metadata.arn_pattern.format(
            region=resource.region,
            account=resource.account,
            id=resource.resource_id,
        )
