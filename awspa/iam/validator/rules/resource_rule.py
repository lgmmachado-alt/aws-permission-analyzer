from __future__ import annotations

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.rule import ValidationRule
from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult


class ResourceRule(ValidationRule):
    """
    Valida o atributo Resource.
    """

    def validate(
        self,
        statement: dict,
        index: int,
        result: ValidationResult,
        catalog: ActionCatalog,
    ) -> None:

        resource = statement.get("Resource")

        if resource == []:

            result.add(
                ValidationIssue(
                    code="EMPTY_RESOURCE",
                    message="Resource cannot be an empty list.",
                    severity="ERROR",
                    statement=index,
                    recommendation='Replace [] with "*"',
                )
            )
