"""
AWS Permission Analyzer

Evidence Statistics
"""

from __future__ import annotations

from awspa.evidence.models import PermissionEvidence
from awspa.evidence.summary import EvidenceSummary


# ======================================================================
# Evidence Statistics
# ======================================================================


class EvidenceStatistics:
    """
    Calculates statistics for collected evidence.
    """

    # ------------------------------------------------------------------

    def build(
        self,
        evidence: PermissionEvidence,
    ) -> EvidenceSummary:
        """
        Builds an EvidenceSummary from a PermissionEvidence object.
        """

        summary = EvidenceSummary()

        #
        # Events
        #
        summary.event_count = evidence.event_count

        summary.unique_events = len(
            evidence.events
        )

        #
        # Resources
        #
        summary.resource_count = len(
            evidence.resources
        )

        summary.unique_resources = len(
            {
                resource.arn
                for resource in evidence.resources
            }
        )

        #
        # Timeline
        #
        summary.first_seen = evidence.first_seen

        summary.last_seen = evidence.last_seen

        if (
            summary.first_seen is not None
            and summary.last_seen is not None
        ):
            summary.days_used = (
                summary.last_seen.date()
                - summary.first_seen.date()
            ).days + 1

        return summary
