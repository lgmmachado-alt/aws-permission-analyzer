from awspa.core.event import CloudTrailEvent
from awspa.core.observed_action import ObservedAction

from awspa.analyzer.permission_extractor import PermissionExtractor
from awspa.analyzer.resource_extractor import ResourceExtractor


class RecommendationBuilder:

    def __init__(self):

        self._permissions = PermissionExtractor()
        self._resources = ResourceExtractor()

    def build(
        self,
        event: CloudTrailEvent,
    ) -> ObservedAction:

        action = self._permissions.extract(event)

        resources = self._resources.extract(event)

        return ObservedAction(
            action=action,
            event=event,
            resources=resources,
        )
