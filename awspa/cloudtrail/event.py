from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True, frozen=True)
class CloudTrailEvent:
    """
    Represents a normalized CloudTrail event.

    Compatível com V2 e preparado para a nova arquitetura do
    Permission Analyzer.
    """

    #
    # Event
    #
    event_id: str
    event_time: datetime | None

    event_source: str
    event_name: str

    aws_region: str
    account_id: str

    #
    # Identity
    #
    identity_type: str | None = None

    username: str | None = None

    user_arn: str | None = None

    principal_id: str | None = None

    access_key: str | None = None

    #
    # STS / AssumeRole
    #
    session_issuer_arn: str | None = None

    session_issuer_name: str | None = None

    session_name: str | None = None

    #
    # Request metadata
    #
    source_ip: str | None = None

    user_agent: str | None = None

    event_category: str | None = None

    management_event: bool = True

    read_only: bool = False

    #
    # Payload
    #
    request_parameters: dict[str, Any] = field(default_factory=dict)

    response_elements: dict[str, Any] = field(default_factory=dict)

    resources: list[dict[str, Any]] = field(default_factory=list)

    raw_event: dict[str, Any] = field(default_factory=dict)

    # ------------------------------------------------------------------
    # Compatibilidade com versões anteriores
    # ------------------------------------------------------------------

    @property
    def raw(self) -> dict[str, Any]:
        return self.raw_event

    @property
    def principal_type(self) -> str | None:
        """
        Compatibilidade com versões anteriores.

        O modelo atual utiliza identity_type como campo oficial.
        """
        return self.identity_type

    @property
    def service(self) -> str:
        if not self.event_source:
            return ""
        return self.event_source.split(".", 1)[0]

    @property
    def action(self) -> str:
        return self.event_name

    @property
    def account(self) -> str:
        return self.account_id

    @property
    def permission(self) -> str:
        if not self.service or not self.action:
            return ""
        return f"{self.service}:{self.action}"
