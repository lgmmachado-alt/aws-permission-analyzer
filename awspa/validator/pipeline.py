from __future__ import annotations

from awspa.output.document import PolicyDocument

from .aws_analyzer_client import AWSAnalyzerClient
from .aws_validator import AWSValidator
from .local_validator import LocalValidator
from .models import ValidationResult
from .policy_validator import PolicyValidator
from .validator_engine import ValidatorEngine


class ValidationPipeline:
    """
    Executes the default policy validation pipeline.
    """

    def __init__(
        self,
        aws_client: AWSAnalyzerClient | None = None,
    ) -> None:

        validators: list[PolicyValidator] = [
            LocalValidator(),
        ]

        if aws_client is not None:
            validators.append(
                AWSValidator(aws_client)
            )

        self._engine = ValidatorEngine(*validators)

    def validate(
        self,
        policy: PolicyDocument,
    ) -> ValidationResult:
        """
        Validates an IAM policy using the configured validators.
        """
        return self._engine.validate(policy)
