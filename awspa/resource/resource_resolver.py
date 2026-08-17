from awspa.cloudtrail.event import CloudTrailEvent
from awspa.core.resource import Resource

from awspa.resource.registry import ExtractorRegistry
from awspa.resource.resolver import ResourceResolver
from awspa.resource.extractors.ec2 import EC2Extractor


class ResourceExtractor:

    def __init__(self):

        registry = ExtractorRegistry()

        registry.register(EC2Extractor())

        self._resolver = ResourceResolver(registry)

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[Resource]:

        return self._resolver.resolve(event)
