"""
AWS Permission Analyzer

Evidence Collector
"""

from __future__ import annotations

from awspa.evidence.confidence import EvidenceConfidence
from awspa.evidence.models import PermissionEvidence
from awspa.evidence.statistics import EvidenceStatistics


class EvidenceCollector:
    """
    Collects evidence from a PermissionResult.

    Responsibilities:

    - Collect observed CloudTrail events
    - Collect accessed resources
    - Determine first/last usage
    - Build statistics
    - Calculate confidence
    """

    def __init__(self) -> None:

        self._statistics = EvidenceStatistics()
        self._confidence = EvidenceConfidence()

    # ------------------------------------------------------------------

    def collect(
        self,
        result,
    ) -> PermissionEvidence:

        evidence = PermissionEvidence(
            action=result.action
        )

        #
        # Events
        #
        for event in getattr(result, "events", []):

            self._collect_event(
                evidence,
                event,
            )

            self._collect_resources(
                evidence,
                event,
            )

        #
        # Summary
        #
        evidence.summary = self._statistics.build(
            evidence
        )

        #
        # Confidence
        #
        self._confidence.calculate(
            evidence
        )

        return evidence

    # ------------------------------------------------------------------

    @staticmethod
    def _collect_event(
        evidence: PermissionEvidence,
        event,
    ) -> None:

        event_name = getattr(
            event,
            "action",
            None,
        )

        if event_name:

            evidence.add_event(
                event_name
            )

        event_time = getattr(
            event,
            "event_time",
            None,
        )

        if event_time is None:
            return

        if (
            evidence.first_seen is None
            or event_time < evidence.first_seen
        ):

            evidence.first_seen = event_time

        if (
            evidence.last_seen is None
            or event_time > evidence.last_seen
        ):

            evidence.last_seen = event_time

    # ------------------------------------------------------------------

    @staticmethod
    def _collect_resources(
        evidence: PermissionEvidence,
        event,
    ) -> None:
        """
        Extract AWS resources from CloudTrail event.
        """

        raw = getattr(
            event,
            "raw",
            None,
        )

        if not raw:
            return

        #
        # Native CloudTrail resources[]
        #
        resources = raw.get(
            "resources",
            [],
        )

        for resource in resources:

            arn = resource.get(
                "ARN"
            ) or resource.get(
                "arn"
            )

            if arn:

                evidence.add_resource(
                    arn
                )

        #
        # Fallback:
        # many AWS services store the ARN here
        #
        request = raw.get(
            "requestParameters",
            {},
        )

        if isinstance(
            request,
            dict,
        ):

            for value in request.values():

                if (
                    isinstance(value, str)
                    and value.startswith("arn:")
                ):

                    evidence.add_resource(
                        value
                    )

        #
        # Response Elements
        #
        response = raw.get(
            "responseElements",
            {},
        )

        if isinstance(
            response,
            dict,
        ):

            for value in response.values():

                if (
                    isinstance(value, str)
                    and value.startswith("arn:")
                ):

                    evidence.add_resource(
                        value
                    )
