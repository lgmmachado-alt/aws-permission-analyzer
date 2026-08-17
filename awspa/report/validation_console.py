from __future__ import annotations

from awspa.validator.models import (
    ValidationFinding,
    ValidationResult,
)


class ValidationConsole:
    """
    Pretty prints IAM policy validation results.

    This class is presentation-only.
    """

    WIDTH = 70

    def print(
        self,
        result: ValidationResult,
    ) -> None:

        print()
        print("=" * self.WIDTH)
        print("IAM POLICY VALIDATION")
        print("=" * self.WIDTH)

        self._print_status(result)
        self._print_summary(result)

        if result.errors:
            self._print_section(
                "ERRORS",
                result.errors,
            )

        if result.warnings:
            self._print_section(
                "WARNINGS",
                result.warnings,
            )

        if result.infos:
            self._print_section(
                "INFORMATION",
                result.infos,
            )

    # ------------------------------------------------------------------

    def _print_status(
        self,
        result: ValidationResult,
    ) -> None:

        print()

        if result.is_valid:
            print("Status : VALID")
        else:
            print("Status : INVALID")

    # ------------------------------------------------------------------

    def _print_summary(
        self,
        result: ValidationResult,
    ) -> None:

        print()
        print("Summary")
        print("-" * self.WIDTH)

        print(f"Errors      : {result.error_count}")
        print(f"Warnings    : {result.warning_count}")
        print(f"Information : {result.info_count}")

    # ------------------------------------------------------------------

    def _print_section(
        self,
        title: str,
        findings: list[ValidationFinding],
    ) -> None:

        print()
        print(title)
        print("-" * self.WIDTH)

        for finding in findings:

            print(
                f"[{finding.source.value}] "
                f"{finding.code}"
            )

            if finding.message:
                print(
                    f"Message        : "
                    f"{finding.message}"
                )

            if finding.recommendation:
                print(
                    f"Recommendation : "
                    f"{finding.recommendation}"
                )

            if finding.documentation:
                print(
                    f"Documentation  : "
                    f"{finding.documentation}"
                )

            print()
