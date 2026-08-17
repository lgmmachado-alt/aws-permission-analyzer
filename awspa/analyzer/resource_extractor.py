from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource

from awspa.resource.bootstrap import create_registry
from awspa.resource.resolver import ResourceResolver


class ResourceExtractor:

    def __init__(self):

        self._resolver = ResourceResolver(
            create_registry()
        )

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        return self._resolver.resolve(event)
