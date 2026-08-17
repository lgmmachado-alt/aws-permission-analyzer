from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


# ---------------------------------------------------------
# STATISTICS
# ---------------------------------------------------------

@dataclass(slots=True)
class LeastPrivilegeStatistics:

    granted: int

    used: int

    unused: int

    reduction: float

    generated: int

    services: int


# ---------------------------------------------------------
# STATEMENT
# ---------------------------------------------------------

@dataclass(slots=True)
class LeastPrivilegeStatement:
    """
    Represents one IAM Statement.
    """

    sid: str = "LeastPrivilegeGenerated"

    effect: str = "Allow"

    actions: list[str] = field(default_factory=list)

    resources: list[str] = field(
        default_factory=lambda: ["*"]
    )

    conditions: dict | None = None


# ---------------------------------------------------------
# POLICY
# ---------------------------------------------------------

@dataclass(slots=True)
class LeastPrivilegePolicy:
    """
    Complete IAM Least Privilege Policy.
    """

    statements: list[LeastPrivilegeStatement] = field(
        default_factory=list
    )

    statistics: LeastPrivilegeStatistics | None = None

    generated_at: datetime = field(
        default_factory=datetime.now
    )
