from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class CloudTrailEvent:
    """
    Represents a single CloudTrail event.
    """

    event_id: str
    event_time: str
    event_source: str
    event_name: str
    aws_region: str

    account_id: str | None = None
    principal_arn: str | None = None
    principal_type: str | None = None

    request_parameters: dict[str, Any] = field(default_factory=dict)
    response_elements: dict[str, Any] = field(default_factory=dict)

    raw_event: dict[str, Any] = field(default_factory=dict)
