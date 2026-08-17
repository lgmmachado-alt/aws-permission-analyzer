from __future__ import annotations

from typing import Any

from .models import (
    ValidationFinding,
    ValidationResult,
    ValidationSeverity,
    ValidationSource,
)


class AWSConverter:
    """
    Converts AWS IAM Access Analyzer findings into
    the internal ValidationResult model.
    """

    _SEVERITY_MAP = {
        "ERROR": ValidationSeverity.ERROR,
        "SECURITY_WARNING": ValidationSeverity.WARNING,
        "WARNING": ValidationSeverity.WARNING,
        "SUGGESTION": ValidationSeverity.INFO,
    }

    @classmethod
    def from_findings(
        cls,
        findings: list[dict[str, Any]],
    ) -> ValidationResult:
        """
        Build a ValidationResult from AWS findings.
        """

        result = ValidationResult()

        for finding in findings:
            result.add(
                cls._from_finding(finding)
            )

        return result

    @classmethod
    def _from_finding(
        cls,
        finding: dict[str, Any],
    ) -> ValidationFinding:

        return ValidationFinding(
            source=ValidationSource.AWS,
            severity=cls._severity(finding),
            code=finding.get("issueCode", "UNKNOWN"),
            message=finding.get("findingDetails", ""),
            recommendation=cls._recommendation(finding),
            documentation=finding.get(
                "learnMoreLink",
                "",
            ),
        )

    @classmethod
    def _severity(
        cls,
        finding: dict[str, Any],
    ) -> ValidationSeverity:

        return cls._SEVERITY_MAP.get(
            finding.get("findingType"),
            ValidationSeverity.INFO,
        )

    @staticmethod
    def _recommendation(
        finding: dict[str, Any],
    ) -> str:
        """
        Generate a user-friendly recommendation from the
        IAM Access Analyzer finding.
        """

        message = finding.get(
            "findingDetails",
            "",
        )

        #
        # INVALID_ACTION
        #
        if "Did you mean" in message:

            suggestion = (
                message
                .split("Did you mean", 1)[1]
                .split("?", 1)[0]
                .strip()
            )

            return (
                f"Substitua a ação IAM por "
                f"'{suggestion}'."
            )

        #
        # Invalid action without suggestion
        #
        if "does not exist" in message:

            return (
                "Revise a ação IAM informada. "
                "O IAM Access Analyzer identificou "
                "uma ação inexistente."
            )

        #
        # Missing permissions
        #
        if "missing" in message.lower():

            return (
                "Adicione a permissão necessária "
                "ou revise a política IAM."
            )

        #
        # Resource problems
        #
        if "resource" in message.lower():

            return (
                "Revise o ARN ou o recurso "
                "referenciado pela política."
            )

        #
        # Condition problems
        #
        if "condition" in message.lower():

            return (
                "Revise a condição IAM utilizada "
                "na política."
            )

        #
        # Generic fallback
        #
        return (
            "Revise esta política antes da implantação. "
            "O IAM Access Analyzer identificou um problema "
            "que deve ser corrigido."
        )
