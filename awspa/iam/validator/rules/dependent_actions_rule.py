from __future__ import annotations

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.rule import ValidationRule
from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult


class DependentActionsRule(ValidationRule):
    """
    Valida se todas as ações dependentes
    estão presentes no mesmo Statement.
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
            return

        if isinstance(actions, str):
            actions = [actions]

        actions_set = set(actions)

        for action in actions:

            if not catalog.exists(action):
                continue

            metadata = catalog.get(action)

            for dependency in metadata.dependent_actions:

                if dependency in actions_set:
                    continue

                result.add(
                    ValidationIssue(
                        code="MISSING_DEPENDENT_ACTION",
                        message=(
                            f"{action} requires "
                            f"'{dependency}'."
                        ),
                        severity="ERROR",
                        statement=index,
                        action=action,
                        recommendation=(
                            f"Add '{dependency}' to this statement."
                        ),
                    )
                )
