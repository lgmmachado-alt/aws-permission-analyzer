from dataclasses import dataclass, field

from awspa.core.resource import Resource
from awspa.core.event import CloudTrailEvent


@dataclass(slots=True)
class ObservedAction:
    """
    Action observed in one CloudTrail event.
    """

    action: str

    event: CloudTrailEvent

    resources: list[Resource] = field(default_factory=list)
