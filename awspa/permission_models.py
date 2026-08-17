"""
AWS Permission Analyzer

Permission Models
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from awspa.cloudtrail_usage import PermissionUsage
from awspa.evidence.models import PermissionEvidence
from awspa.policy_models import GrantedPermission


# ----------------------------------------------------------------------
# Severity
# ----------------------------------------------------------------------


class Severity(str, Enum):

    CRITICAL = "Critical"

    HIGH = "High"

    MEDIUM = "Medium"

    LOW = "Low"

    INFO = "Info"

    UNKNOWN = "Unknown"


# ----------------------------------------------------------------------
# Permission Risk
# ----------------------------------------------------------------------


@dataclass(slots=True)
class PermissionRisk:

    severity: Severity = Severity.UNKNOWN

    score: int = 0

    privilege_escalation: bool = False

    reason: str = ""

    mitre: list[str] = field(default_factory=list)

    cis: list[str] = field(default_factory=list)


# ----------------------------------------------------------------------
# Permission Result
# ----------------------------------------------------------------------


@dataclass(slots=True)
class PermissionResult:

    permission: GrantedPermission

    usage: PermissionUsage = field(
        default_factory=lambda: PermissionUsage(
            permission=""
        )
    )

    risk: PermissionRisk = field(
        default_factory=PermissionRisk
    )

    recommendation: str = ""

    #
    # Evidence Engine
    #
    evidence: PermissionEvidence = field(
        default_factory=lambda: PermissionEvidence(
            action=""
        )
    )

    #
    # Recommendation Engine V2
    #
    events: list = field(
        default_factory=list
    )

    resources: list = field(
        default_factory=list
    )

    #
    # Ações IAM realmente observadas no CloudTrail
    #
    observed_actions: list[str] = field(
        default_factory=list
    )

    # ---------------------------------------------------------

    @property
    def used(self) -> bool:
        return self.usage.used

    # ---------------------------------------------------------

    @property
    def score(self) -> int:
        return self.risk.score

    # ---------------------------------------------------------

    @property
    def severity(self) -> Severity:
        return self.risk.severity

    # ---------------------------------------------------------

    @property
    def action(self) -> str:
        return self.permission.action

    # ---------------------------------------------------------

    @property
    def effect(self) -> str:
        return self.permission.effect

    # ---------------------------------------------------------

    @property
    def resource(self) -> str:
        return self.permission.resource

    # ---------------------------------------------------------

    @property
    def condition(self):
        return self.permission.condition

    # ---------------------------------------------------------

    @property
    def wildcard(self) -> bool:
        return self.permission.wildcard

    # ---------------------------------------------------------

    @property
    def last_used(self):
        return self.usage.last_used

    # ---------------------------------------------------------

    @property
    def event_count(self) -> int:
        return self.usage.event_count

    # ---------------------------------------------------------

    @property
    def policies(self) -> list[str]:
        return self.permission.policy_names
