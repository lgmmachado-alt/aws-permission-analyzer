from __future__ import annotations

from typing import Any

from .models import ValidationResult
from .policy_validator import PolicyValidator


class ValidatorEngine:
    """
    Executes one or more policy validators and
    aggregates their results.
    """

    def __init__(
        self,
        *validators: PolicyValidator,
    ) -> None:
        self._validators = validators

    def validate(
        self,
        policy: dict[str, Any],
    ) -> ValidationResult:
        """
        Execute all configured validators.
        """

        result = ValidationResult()

        for validator in self._validators:

            partial = validator.validate(policy)

            result.merge(partial)

        return result
