"""
Resource Overlap Analyzer.

Calculates resource intersection between statements.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Overlap:

    left: int
    right: int

    shared: int

    left_only: int
    right_only: int

    percent: float


class ResourceOverlapAnalyzer:

    def analyze(
        self,
        statements: list[dict],
    ) -> list[Overlap]:

        overlaps: list[Overlap] = []

        for left in range(len(statements)):

            left_resources = self._resource_set(
                statements[left]
            )

            if not left_resources:
                continue

            for right in range(left + 1, len(statements)):

                right_resources = self._resource_set(
                    statements[right]
                )

                if not right_resources:
                    continue

                shared = left_resources & right_resources

                if not shared:
                    continue

                percent = (
                    len(shared)
                    / min(
                        len(left_resources),
                        len(right_resources),
                    )
                ) * 100

                overlaps.append(
                    Overlap(
                        left=left,
                        right=right,
                        shared=len(shared),
                        left_only=len(
                            left_resources - shared
                        ),
                        right_only=len(
                            right_resources - shared
                        ),
                        percent=percent,
                    )
                )

        overlaps.sort(
            key=lambda item: item.percent,
            reverse=True,
        )

        return overlaps

    @staticmethod
    def _resource_set(
        statement: dict,
    ) -> set[str]:

        resources = statement.get(
            "Resource",
            [],
        )

        if isinstance(resources, str):
            resources = [resources]

        return set(resources)
