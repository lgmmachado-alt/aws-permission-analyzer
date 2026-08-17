from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field


@dataclass(slots=True)
class ParsedAction:
    name: str
    description: str
    access_level: str
    resource_types: list[str]
    condition_keys: list[str]
    dependent_actions: list[str]


@dataclass(slots=True)
class ParsedResource:
    """
    Resource definition extracted from the AWS
    Service Authorization Reference.
    """

    name: str

    arn: str

    condition_keys: list[str]

    #
    # Metadata used by the new ResourceResolver.
    #
    builder: str | None = None

    paths: list[str] = field(
        default_factory=list,
    )


@dataclass(slots=True)
class ParsedService:

    service: str

    actions: list[ParsedAction] = field(
        default_factory=list,
    )

    resources: dict[
        str,
        ParsedResource,
    ] = field(
        default_factory=dict,
    )
