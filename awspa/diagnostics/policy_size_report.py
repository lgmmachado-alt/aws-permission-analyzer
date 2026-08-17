"""
AWS Permission Analyzer

Policy Size Report.
"""

from __future__ import annotations

import json


class PolicySizeReport:
    """
    Reports the size of the generated IAM policy.

    Helps identify which statements consume most
    of the available IAM policy size.
    """

    AWS_POLICY_LIMIT = 10240

    # ------------------------------------------------------------------

    def print(
        self,
        document: dict,
    ) -> None:

        statements = document.get(
            "Statement",
            [],
        )

        total_size = len(
            json.dumps(
                document,
                separators=(",", ":"),
            )
        )

        print()
        print("=" * 70)
        print("POLICY SIZE REPORT")
        print("=" * 70)

        print(
            f"Total Size............. {total_size}"
        )

        print(
            f"AWS Limit.............. {self.AWS_POLICY_LIMIT}"
        )

        print(
            f"Remaining.............. "
            f"{self.AWS_POLICY_LIMIT - total_size}"
        )

        print()

        ranking = []

        for statement in statements:

            actions = statement.get(
                "Action",
                [],
            )

            resources = statement.get(
                "Resource",
                [],
            )

            if isinstance(actions, str):
                actions = [actions]

            if isinstance(resources, str):
                resources = [resources]

            ranking.append(
                {
                    "sid": statement.get("Sid", "-"),
                    "statement": statement,
                    "size": len(
                        json.dumps(
                            statement,
                            separators=(",", ":"),
                        )
                    ),
                    "actions": actions,
                    "resources": resources,
                }
            )

        ranking.sort(
            key=lambda item: item["size"],
            reverse=True,
        )

        print("-" * 70)

        print(
            f"{'Statement':15}"
            f"{'Chars':>10}"
            f"{'Actions':>10}"
            f"{'Resources':>12}"
        )

        print("-" * 70)

        for item in ranking:

            print(
                f"{item['sid']:15}"
                f"{item['size']:>10}"
                f"{len(item['actions']):>10}"
                f"{len(item['resources']):>12}"
            )

        print("=" * 70)

        #
        # Largest statements
        #
        print()
        print("TOP STATEMENT DETAILS")
        print("-" * 70)

        for item in ranking[:3]:

            resources = item["resources"]

            lengths = [
                len(resource)
                for resource in resources
            ]

            print()

            print("=" * 70)
            print(item["sid"])
            print("=" * 70)

            print(
                f"Characters......... {item['size']}"
            )

            print(
                f"Actions............ "
                f"{len(item['actions'])}"
            )

            print(
                f"Resources.......... "
                f"{len(resources)}"
            )

            if lengths:

                print(
                    f"Average ARN........ "
                    f"{sum(lengths)//len(lengths)}"
                )

                print(
                    f"Largest ARN........ "
                    f"{max(lengths)}"
                )

                print(
                    f"Smallest ARN....... "
                    f"{min(lengths)}"
                )

            print()

            print("Actions")

            for action in item["actions"]:

                print(
                    f"  {action}"
                )

            print()

            print("Largest Resources")

            for resource in sorted(
                resources,
                key=len,
                reverse=True,
            )[:10]:

                print(
                    f"{len(resource):>4}  {resource}"
                )

        print("=" * 70)
