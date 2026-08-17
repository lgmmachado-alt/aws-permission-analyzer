from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class ResourceType:
    """
    Resource metadata extracted from the AWS
    Service Authorization Reference.
    """

    name: str

    arn_pattern: str

    #
    # Builder registered in BuilderRegistry.
    #
    builder: str | None = None

    #
    # CloudTrail JSON paths used by
    # the ResourceResolver.
    #
    paths: list[str] = field(
        default_factory=list,
    )


@dataclass(slots=True)
class Action:

    action: str

    service: str

    access_level: str

    supports_resource: bool

    resource_types: list[ResourceType] = field(
        default_factory=list,
    )

    supports_conditions: bool = False

    condition_keys: list[str] = field(
        default_factory=list,
    )

    dependent_actions: list[str] = field(
        default_factory=list,
    )

    description: str = ""

    def to_dict(self) -> dict:

        return {
            "action": self.action,
            "service": self.service,
            "access_level": self.access_level,
            "supports_resource": self.supports_resource,
            "resource_types": [
                {
                    "name": r.name,
                    "arn_pattern": r.arn_pattern,
                    "builder": r.builder,
                    "paths": r.paths,
                }
                for r in self.resource_types
            ],
            "supports_conditions": self.supports_conditions,
            "condition_keys": sorted(
                self.condition_keys
            ),
            "dependent_actions": sorted(
                self.dependent_actions
            ),
            "description": self.description,
        }
