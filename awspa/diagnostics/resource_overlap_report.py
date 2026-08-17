"""
Resource Overlap Report.
"""

from __future__ import annotations

from awspa.optimizer.resource_overlap_analyzer import (
    ResourceOverlapAnalyzer,
)


class ResourceOverlapReport:

    def print(
        self,
        document: dict,
    ) -> None:

        statements = document.get(
            "Statement",
            [],
        )

        overlaps = ResourceOverlapAnalyzer().analyze(
            statements
        )

        print()
        print("=" * 70)
        print("RESOURCE OVERLAP REPORT")
        print("=" * 70)

        if not overlaps:

            print("No overlapping resources found.")
            print("=" * 70)
            return

        print(
            f"{'Left':>5}"
            f"{'Right':>7}"
            f"{'Shared':>10}"
            f"{'LeftOnly':>12}"
            f"{'RightOnly':>12}"
            f"{'Overlap':>11}"
        )

        print("-" * 70)

        for item in overlaps[:20]:

            print(
                f"{item.left:>5}"
                f"{item.right:>7}"
                f"{item.shared:>10}"
                f"{item.left_only:>12}"
                f"{item.right_only:>12}"
                f"{item.percent:>10.1f}%"
            )

        print("=" * 70)
