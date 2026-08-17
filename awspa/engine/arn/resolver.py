from __future__ import annotations

from awspa.engine.arn.base import ArnResolver
from awspa.engine.arn.resolvers.ec2 import EC2ArnResolver
from awspa.models import ResourceReference


DEFAULT_RESOLVERS: list[ArnResolver] = [

    EC2ArnResolver(),

]


class ResourceArnResolver:
    """
    Resolve o ARN de um ResourceReference.
    """

    def __init__(
        self,
        resolvers: list[ArnResolver] | None = None,
    ):

        self._resolvers = (
            resolvers
            or DEFAULT_RESOLVERS
        )

    def resolve(
        self,
        resource: ResourceReference,
    ) -> str:

        for resolver in self._resolvers:

            if resolver.supports(resource):

                return resolver.resolve(resource)

        return resource.arn
