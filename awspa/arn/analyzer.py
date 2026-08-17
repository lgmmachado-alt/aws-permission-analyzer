"""
AWS Permission Analyzer

ARN Analyzer.
"""

from __future__ import annotations

from collections import Counter
from awspa.arn.report import ArnReport
from awspa.resource.models import ResourceReference



class ArnAnalyzer:
    """
    Analyzes observed ARN naming patterns.

    This component does not classify or optimize ARNs.
    It only discovers common naming prefixes that may
    later be used by ArnClassifier.
    """

    # ------------------------------------------------------------------

    def analyze(
        self,
        resources: list[ResourceReference],
    ) -> Counter[str]:

        families: Counter[str] = Counter()

        for resource in resources:

            family = self._family(resource)

            if family:

                families[family] += 1

        return families

    # ------------------------------------------------------------------

    def print(
        self,
        families: Counter[str],
    ) -> None:

        print()
        print("=" * 70)
        print("ARN FAMILIES")
        print("=" * 70)

        if not families:

            print("No ARN families detected.")
            return

        for family, count in families.most_common():

            print(
                f"{family:40}"
                f"{count:>6}"
            )

    # ------------------------------------------------------------------

    def _family(
        self,
        resource: ResourceReference,
    ) -> str | None:

        #
        # We only analyze IAM resources for now.
        #
        if resource.service != "iam":

            return None

        name = resource.resource_id

        #
        # Split by common separators.
        #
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
