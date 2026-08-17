from __future__ import annotations

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.rule import ValidationRule
from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult


class WildcardRule(ValidationRule):
    """
    Valida Actions que obrigatoriamente
    utilizam Resource="*".
    """

    def validate(
        self,
        statement: dict,
        index: int,
        result: ValidationResult,
        catalog: ActionCatalog,
    ) -> None:

        actions = statement.get("Action")
        resource = statement.get("Resource")

        if actions is None or resource is None:
            return

        if isinstance(actions, str):
            actions = [actions]

        for action in actions:

            if not catalog.exists(action):
                continue

            metadata = catalog.get(action)

            if metadata.supports_resource:
                continue

            if resource != "*":

                result.add(
                    ValidationIssue(
                        code="WILDCARD_REQUIRED",
                        message=(
                            f"{action} must use Resource='*'."
                        ),
                        severity="ERROR",
                        statement=index,
                        action=action,
                        recommendation=(
                            "Replace Resource with '*'."
                        ),
                    )
                )
