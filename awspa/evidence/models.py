"""
AWS Permission Analyzer

Evidence Models
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from awspa.evidence.summary import EvidenceSummary


# ======================================================================
# Resource Evidence
# ======================================================================


@dataclass(slots=True)
class ResourceEvidence:
    """
    Evidence collected for one AWS resource.
    """

    arn: str

    event_count: int = 0


# ======================================================================
# Permission Evidence
# ======================================================================


@dataclass(slots=True)
class PermissionEvidence:
    """
    Evidence collected for one IAM Action.
    """

    #
    # IAM Action
    #
    action: str

    #
    # Timeline
    #
    first_seen: datetime | None = None

    last_seen: datetime | None = None

    #
    # Events
    #
    event_count: int = 0

    events: set[str] = field(
        default_factory=set
    )

    #
    # Resources
    #
    resources: list[
        ResourceEvidence
    ] = field(
        default_factory=list
    )

    #
    # Calculated summary
    #
    summary: EvidenceSummary = field(
        default_factory=EvidenceSummary
    )

    # ------------------------------------------------------------------

    def add_event(
        self,
        event_name: str,
    ) -> None:
        """
        Registers one observed CloudTrail event.
        """

        self.events.add(event_name)
        self.event_count += 1

    # ------------------------------------------------------------------

    def add_resource(
        self,
        arn: str,
    ) -> None:
        """
        Registers one AWS resource.
        """

        self.resources.append(
            ResourceEvidence(
                arn=arn
            )
        )
