from __future__ import annotations

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.rules.action_exists_rule import (
    ActionExistsRule,
)
from awspa.iam.validator.rules.resource_rule import (
    ResourceRule,
)
from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult
from awspa.iam.validator.rules.wildcard_rule import WildcardRule
from awspa.iam.validator.rule_registry import RuleRegistry


class CompatibilityValidator:
    """
    Orquestrador das regras
    de validação IAM.
    """

    def __init__(self) -> None:

        self._catalog = ActionCatalog()


        self._rules = RuleRegistry.default()

    def validate(
        self,
        policy: dict,
    ) -> ValidationResult:

        result = ValidationResult()

        statements = policy.get("Statement")

        if statements is None:

            result.add(
                ValidationIssue(
                    code="MISSING_STATEMENT",
                    message="Policy does not contain Statement.",
                    severity="ERROR",
                )
            )

            return result

        if not isinstance(statements, list):
            statements = [statements]

        for index, statement in enumerate(statements):

            for rule in self._rules:

                rule.validate(
                    statement,
                    index,
                    result,
                    self._catalog,
                )

        return result
