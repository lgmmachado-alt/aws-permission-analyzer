"""
AWS Permission Analyzer

CSV Report
"""

from __future__ import annotations

import csv
from pathlib import Path

from awspa.permission_models import PermissionResult


class CSVReport:

    HEADER = [

        "Action",

        "Resource",

        "Effect",

        "Used",

        "Events",

        "Last Used",

        "Severity",

        "Score",

        "Recommendation",

        "Policies",

    ]

    # ------------------------------------------------------------

    def save(

        self,

        results: list[PermissionResult],

        filename: str,

    ) -> None:

        output = Path(filename)

        output.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        with output.open(

            "w",

            newline="",

            encoding="utf-8",

        ) as fp:

            writer = csv.writer(fp)

            writer.writerow(self.HEADER)

            for item in sorted(

                results,

                key=lambda x: (

                    -x.score,

                    x.action.lower(),

                ),

            ):

                last_used = ""

                if item.last_used:

                    last_used = item.last_used.strftime(

                        "%Y-%m-%d %H:%M:%S"

                    )

                writer.writerow(

                    [

                        item.action,

                        item.resource,

                        item.permission.effect,

                        "Yes" if item.used else "No",

                        item.event_count,

                        last_used,

                        item.severity,

                        item.score,

                        item.recommendation,

                        ", ".join(item.policies),

                    ]

                )

        print()

        print("=" * 70)

        print("CSV report generated")

        print(output)

        print("=" * 70)
