"""
AWS Permission Analyzer

Evidence Confidence
"""

from __future__ import annotations

from awspa.evidence.models import PermissionEvidence


# ======================================================================
# Evidence Confidence
# ======================================================================


class EvidenceConfidence:
    """
    Calculates the confidence level for collected evidence.
    """

    # ------------------------------------------------------------------

    def calculate(
        self,
        evidence: PermissionEvidence,
    ) -> PermissionEvidence:
        """
        Calculates confidence based on collected evidence.
        """

        summary = evidence.summary

        score = 0

        #
        # Number of events
        #
        score += min(
            summary.event_count,
            50,
        )

        #
        # Number of distinct resources
        #
        score += min(
            summary.unique_resources * 5,
            20,
        )

        #
        # Number of distinct days
        #
        score += min(
            summary.days_used,
            20,
        )

        #
        # Number of distinct event types
        #
        score += min(
            summary.unique_events * 2,
            10,
        )

        score = min(
            score,
            100,
        )

        summary.confidence = score

        #
        # Human explanation
        #
        if score >= 90:

            summary.confidence_reason = (
                "Strong evidence collected."
            )

        elif score >= 70:

            summary.confidence_reason = (
                "High confidence."
            )

        elif score >= 50:

            summary.confidence_reason = (
                "Moderate confidence."
            )

        elif score >= 30:

            summary.confidence_reason = (
                "Limited evidence."
            )

        else:

            summary.confidence_reason = (
                "Insufficient evidence."
            )

        return evidence
