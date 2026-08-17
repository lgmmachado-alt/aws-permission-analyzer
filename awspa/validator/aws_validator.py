from __future__ import annotations

from typing import Any

from .aws_analyzer_client import AWSAnalyzerClient
from .aws_converter import AWSConverter
from .models import ValidationResult
from .policy_validator import PolicyValidator


class AWSValidator(PolicyValidator):
    """
    Validator that delegates IAM policy validation to
    AWS IAM Access Analyzer.
    """

    def __init__(
        self,
        client: AWSAnalyzerClient,
    ) -> None:
        self._client = client

    def validate(
        self,
        policy: dict[str, Any],
    ) -> ValidationResult:
        """
        Validate an IAM policy using AWS Access Analyzer.
        """

        response = self._client.validate_policy(
            policy
        )

        return AWSConverter.from_findings(
            response.get("findings", [])
        )
