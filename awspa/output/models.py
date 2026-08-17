"""
AWS Permission Analyzer

IAM output models.
"""

from __future__ import annotations

from dataclasses import dataclass, field


# ======================================================================
# IAM Statement
# ======================================================================

@dataclass(slots=True)
class IAMStatement:
    """
    Represents a final IAM policy statement.
    """

    effect: str

    actions: list[str] = field(
        default_factory=list
    )

    resources: list[str] = field(
        default_factory=list
    )


# ======================================================================
# IAM Policy
# ======================================================================

@dataclass(slots=True)
class IAMPolicy:
    """
    Final IAM Policy.
    """

    version: str = "2012-10-17"

    statements: list[
        IAMStatement
    ] = field(
        default_factory=list
    )
