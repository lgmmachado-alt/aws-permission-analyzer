from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ResourceTypeMetadata:
    """
    Represents one IAM resource type.
    """

    name: str
    arn_pattern: str

    def matches(self, arn: str) -> bool:
        return self.arn_pattern in arn
