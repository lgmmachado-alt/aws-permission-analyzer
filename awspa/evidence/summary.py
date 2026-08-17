"""
AWS Permission Analyzer

Evidence Summary
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


# ======================================================================
# Evidence Summary
# ======================================================================


@dataclass(slots=True)
class EvidenceSummary:
    """
    Statistical summary of the evidence collected for one permission.
    """

    #
    # Events
    #
    event_count: int = 0

    unique_events: int = 0

    #
    # Resources
    #
    resource_count: int = 0

    unique_resources: int = 0

    #
    # Timeline
    #
    first_seen: datetime | None = None

    last_seen: datetime | None = None

    days_used: int = 0

    #
    # Confidence (calculated later)
    #
    confidence: int = 0

    confidence_reason: str = ""
