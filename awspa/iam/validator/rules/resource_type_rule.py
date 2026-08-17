from __future__ import annotations

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.rule import ValidationRule
from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult


class ResourceTypeRule(ValidationRule):
    """
    Valida se o Resource ARN é compatível
    com a Action IAM.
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

        if resource == "*":
            return

        if isinstance(actions, str):
            actions = [actions]

        for action in actions:

            if not catalog.exists(action):
                continue

            metadata = catalog.get(action)

            if not metadata.supports_resource:
                continue

            matched = any(
                resource_type.matches(resource)
                for resource_type in metadata.resource_types
            )

            if matched:
                continue

            expected = ", ".join(
                resource_type.name
                for resource_type in metadata.resource_types
            )

            result.add(
                ValidationIssue(
                    code="INVALID_RESOURCE_TYPE",
                    message=(
                        f"{action} expects resource type "
                        f"'{expected}'."
                    ),
                    severity="ERROR",
                    statement=index,
                    action=action,
                    recommendation=(
                        "Use a compatible ARN for this action."
                    ),
                )
            )
