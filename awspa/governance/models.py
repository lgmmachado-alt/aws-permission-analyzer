from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class PolicySummary:

    name: str

    policy_type: str

    granted: int = 0

    used: int = 0

    unused: int = 0

    coverage: float = 0.0

    permissions: list[str] = field(default_factory=list)
