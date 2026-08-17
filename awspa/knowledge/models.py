"""
AWS Permission Analyzer

Knowledge Models.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ActionMetadata:
    """
    Metadata describing an AWS action.
    """

    service: str
    action: str
    access_level: str = ""

    supports_resource: bool = True
    resource_type: str | None = None
    wildcard_only: bool = False

    dependent_actions: list[str] = field(
        default_factory=list
    )

    notes: str = ""


@dataclass(frozen=True)
class ResourceMetadata:
    """
    Metadata describing an AWS resource.
    """

    service: str
    resource_type: str
    arn_pattern: str
