"""
AWS Permission Analyzer

ARN Report.
"""

from __future__ import annotations

from collections import Counter

from awspa.resource.models import ResourceReference


class ArnReport:
    """
    Produces statistics about resolved ARNs.
    """

    # ------------------------------------------------------------------

    def print(
        self,
        resources: list[ResourceReference],
    ) -> None:

        if not resources:
            return

        #
        # Unique ARNs
        #
        unique = sorted(
            {
                resource.arn
                for resource in resources
            }
        )

        total_chars = sum(
            len(arn)
            for arn in unique
        )

        average = (
            total_chars / len(unique)
            if unique
            else 0
        )

        longest = sorted(
            unique,
            key=len,
            reverse=True,
        )

        prefixes = Counter()

        for arn in unique:

            prefixes[
                self._prefix(arn)
            ] += 1

        print()
        print("=" * 70)
        print("ARN REPORT")
        print("=" * 70)

        print(f"Resources.............. {len(resources)}")
        print(f"Unique ARNs............ {len(unique)}")
        print(f"Characters............. {total_chars}")
        print(f"Average ARN Length..... {average:.1f}")
        print(f"Longest ARN............ {len(longest[0])}")

        print()
        print("-" * 70)
        print("TOP PREFIXES")
        print("-" * 70)

        for prefix, count in prefixes.most_common():

            print(
                f"{prefix:<35}"
                f"{count:>6}"
            )

        print()
        print("-" * 70)
        print("TOP 20 LONGEST ARNS")
        print("-" * 70)

        for arn in longest[:20]:

            print(
                f"{len(arn):>4}  {arn}"
            )

        print("=" * 70)

    # ------------------------------------------------------------------

    @staticmethod
    def _prefix(
        arn: str,
    ) -> str:

        if ":role/" in arn:

            name = arn.split(
                ":role/",
                1,
            )[1]

        elif ":user/" in arn:

            name = arn.split(
                ":user/",
                1,
            )[1]

        else:

            return "OTHER"

        for separator in (
            "--",
            "_",
            "-",
        ):

            if separator in name:

                return name.split(
                    separator,
                    1,
                )[0]

        return name
