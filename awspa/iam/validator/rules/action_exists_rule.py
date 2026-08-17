from __future__ import annotations

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.rule import ValidationRule
from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult


class ActionExistsRule(ValidationRule):
    """
    Verifica se todas as Actions
    existem no catálogo.
    """

    def validate(
        self,
        statement: dict,
        index: int,
        result: ValidationResult,
        catalog: ActionCatalog,
    ) -> None:

        actions = statement.get("Action")

        if actions is None:

            result.add(
                ValidationIssue(
                    code="MISSING_ACTION",
                    message="Statement has no Action.",
                    severity="ERROR",
                    statement=index,
                )
            )

            return

        if isinstance(actions, str):
            actions = [actions]

        for action in actions:

            if not catalog.exists(action):

                result.add(
                    ValidationIssue(
                        code="UNKNOWN_ACTION",
                        message=f"Unknown IAM Action: {action}",
                        severity="ERROR",
                        statement=index,
                        action=action,
                    )
                )
