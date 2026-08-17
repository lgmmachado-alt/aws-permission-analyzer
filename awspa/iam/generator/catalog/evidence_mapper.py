from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PathEvidence:
    """
    Evidence observed for one AWS action/resource type.
    """

    service: str
    action: str
    resource_type: str
    path: str
    occurrences: int


class EvidenceMapper:
    """
    Maps observed CloudTrail paths to known
    service/action/resource metadata.
    """

    def map(
        self,
        observations: Counter[str],
        service: str,
        action: str,
        resource_type: str,
        candidate_paths: list[str],
    ) -> list[PathEvidence]:

        evidence: list[PathEvidence] = []

        for path in candidate_paths:

            occurrences = observations.get(
                path,
                0,
            )

            if occurrences <= 0:
                continue

            evidence.append(
                PathEvidence(
                    service=service,
                    action=action,
                    resource_type=resource_type,
                    path=path,
                    occurrences=occurrences,
                )
            )

        return evidence
