from __future__ import annotations

from collections import defaultdict

from .evidence_mapper import PathEvidence


class EvidenceCatalog:
    """
    Stores observed CloudTrail path evidence.
    """

    def __init__(self) -> None:

        self._evidence: dict[
            tuple[str, str, str],
            list[PathEvidence],
        ] = defaultdict(list)

    # ---------------------------------------------------------

    def add(
        self,
        evidence: PathEvidence,
    ) -> None:

        key = (
            evidence.service,
            evidence.action,
            evidence.resource_type,
        )

        existing = self._evidence[key]

        if evidence in existing:
            return

        existing.append(evidence)

    # ---------------------------------------------------------

    def add_all(
        self,
        evidence: list[PathEvidence],
    ) -> None:

        for item in evidence:
            self.add(item)

    # ---------------------------------------------------------

    def get(
        self,
        service: str,
        action: str,
        resource_type: str,
    ) -> list[PathEvidence]:

        return list(
            self._evidence.get(
                (
                    service,
                    action,
                    resource_type,
                ),
                [],
            )
        )

    # ---------------------------------------------------------

    def paths(
        self,
        service: str,
        action: str,
        resource_type: str,
    ) -> list[str]:

        return [
            item.path
            for item in self.get(
                service=service,
                action=action,
                resource_type=resource_type,
            )
        ]

    # ---------------------------------------------------------

    def count(self) -> int:

        return sum(
            len(items)
            for items in self._evidence.values()
        )
