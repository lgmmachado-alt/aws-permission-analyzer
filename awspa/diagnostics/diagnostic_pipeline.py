"""
AWS Permission Analyzer

Diagnostic Pipeline.
"""

from __future__ import annotations
from awspa.diagnostics.policy_size_report import PolicySizeReport
from awspa.arn.report import ArnReport



class DiagnosticPipeline:
    """
    Executes diagnostic components.

    Diagnostics never modify the generated policy.
    They only produce information for the user.
    """

    def __init__(self) -> None:

        self._arn_report = ArnReport()
        self._policy_size_report = PolicySizeReport()


    # ------------------------------------------------------------------

    def run(
        self,
        permissions,
        document,
    ) -> None:

        resources = []

        for permission in permissions:

            resources.extend(
                permission.resources
            )

        self._arn_report.print(
            resources
        )

        self._policy_size_report.print(
            document
        )
