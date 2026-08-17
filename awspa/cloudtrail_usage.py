from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class PermissionUsage:

    permission: str

    used: bool = False

    event_count: int = 0

    last_used: datetime | None = None

    matched_actions: list[str] = field(
        default_factory=list
    )
