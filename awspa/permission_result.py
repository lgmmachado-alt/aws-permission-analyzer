from __future__ import annotations

from dataclasses import dataclass, field

from awspa.policy_models import (
    GrantedPermission,
    PermissionRisk,
    PermissionUsage,
)


@dataclass(slots=True)
class PermissionResult:

    permission: GrantedPermission

    usage: PermissionUsage = field(
        default_factory=PermissionUsage
    )

    risk: PermissionRisk = field(
        default_factory=PermissionRisk
    )

    recommendation: str = ""

    #
    # Eventos do CloudTrail associados à permissão
    #
    events: list = field(
        default_factory=list
    )

    #
    # Recursos encontrados durante a análise
    #
    resources: list = field(
        default_factory=list
    )

    #
    # Ações IAM realmente observadas no CloudTrail
    #
    observed_actions: list[str] = field(
        default_factory=list
    )

    # ------------------------------------------------------------

    @property
    def used(self) -> bool:
        return self.usage.used

    # ------------------------------------------------------------

    @property
    def score(self) -> int:
        return self.risk.score

    # ------------------------------------------------------------

    @property
    def severity(self):
        return self.risk.level

    # ------------------------------------------------------------

    @property
    def action(self):
        return self.permission.action

    # ------------------------------------------------------------

    @property
    def resource(self):
        return self.permission.resource

    # ------------------------------------------------------------

    @property
    def last_used(self):
        return self.usage.last_used

    # ------------------------------------------------------------

    @property
    def event_count(self):
        return self.usage.event_count

    # ------------------------------------------------------------

    @property
    def policies(self):
        return self.permission.policy_names

    # ------------------------------------------------------------

    @property
    def effect(self):
        return self.permission.effect
