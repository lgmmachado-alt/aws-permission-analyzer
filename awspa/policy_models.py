from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


# ------------------------------------------------------------
# ORIGEM
# ------------------------------------------------------------

@dataclass(slots=True)
class PermissionSource:
    policy_name: str
    policy_type: str
    source: str


# ------------------------------------------------------------
# USAGE (CRÍTICO - FIX)
# ------------------------------------------------------------

@dataclass(slots=True)
class PermissionUsage:
    used: bool = False
    event_count: int = 0
    last_used: datetime | None = None


# ------------------------------------------------------------
# RISK
# ------------------------------------------------------------

@dataclass(slots=True)
class PermissionRisk:
    level: str = "Unknown"
    score: int = 0
    reason: str = ""


# ------------------------------------------------------------
# GRANTED PERMISSION (FIX PRINCIPAL)
# ------------------------------------------------------------

@dataclass(slots=True)
class GrantedPermission:

    action: str
    effect: str
    resource: str

    condition: dict[str, Any] | None = None

    wildcard: bool = False
    expanded: bool = False

    sources: list[PermissionSource] = field(default_factory=list)

    #
    # FIX CRÍTICO: SEM ISSO O ENGINE QUEBRA
    #
    usage: PermissionUsage = field(default_factory=PermissionUsage)

    risk: PermissionRisk = field(default_factory=PermissionRisk)

    recommendation: str = ""

    from awspa.models import CloudTrailEvent, ResourceReference

    ...

    events: list[CloudTrailEvent] = field(default_factory=list)

    resources: list[ResourceReference] = field(default_factory=list)

    # --------------------------------------------------------

    def add_source(
        self,
        policy_name: str,
        policy_type: str,
        source: str,
    ) -> None:

        for item in self.sources:

            if (
                item.policy_name == policy_name
                and item.policy_type == policy_type
                and item.source == source
            ):
                return

        self.sources.append(
            PermissionSource(
                policy_name=policy_name,
                policy_type=policy_type,
                source=source,
            )
        )

    # --------------------------------------------------------

    @property
    def policy_names(self) -> list[str]:

        return sorted(
            {s.policy_name for s in self.sources}
        )

    # --------------------------------------------------------

    @property
    def has_wildcard(self) -> bool:
        return "*" in self.action
