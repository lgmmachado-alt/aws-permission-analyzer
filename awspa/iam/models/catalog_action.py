from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class ResourceType:
    """
    IAM Resource Type metadata.
    """

    name: str
    arn_pattern: str

    builder: str | None = None

    paths: list[str] = field(default_factory=list)


@dataclass(slots=True)
class CatalogAction:
    """
    Complete IAM Action metadata.
    """

    action: str
    service: str

    access_level: str | None

    supports_resource: bool

    resource_types: list[ResourceType]

    supports_conditions: bool

    condition_keys: list[str]

    dependent_actions: list[str]

    description: str | None
