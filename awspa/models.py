"""
AWS Permission Analyzer

Modelos utilizados pela aplicação.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


# ======================================================================
# Resource Reference
# ======================================================================

@dataclass(slots=True)
class ResourceReference:
    """
    Recurso AWS resolvido pelo ResourceResolver.
    """

    arn: str

    service: str

    resource_type: str

    resource_id: str

    account: str

    region: str


# ======================================================================
# CloudTrail Event
# ======================================================================

@dataclass(slots=True)
class CloudTrailEvent:
    """
    Evento normalizado do CloudTrail.

    O atributo 'raw' preserva o documento original para componentes
    especializados que precisem acessar informações não normalizadas.

    O atributo 'resources' é preenchido posteriormente pelo
    ResourceResolver.
    """

    account: str

    event_time: datetime

    service: str

    action: str

    permission: str

    username: Optional[str]

    arn: Optional[str]

    principal_id: Optional[str]

    access_key: Optional[str]

    source_ip: Optional[str]

    user_agent: Optional[str]

    event_type: Optional[str]

    aws_region: Optional[str]

    raw: dict

    resources: list[ResourceReference] = field(
        default_factory=list
    )
