from __future__ import annotations

from typing import Any

from .models import ValidationResult
from .policy_validator import PolicyValidator


class LocalValidator(PolicyValidator):
    """
    Performs local IAM policy validation.

    This validator executes rules that do not require
    communication with AWS.
    """

    def validate(
        self,
        policy: dict[str, Any],
    ) -> ValidationResult:
        """
        Validate an IAM policy using local rules.
        """

        result = ValidationResult()

        #
        # Sprint 2.2
        #
        # Examples:
        #
        # - Missing Version
        # - Empty Statement
        # - Invalid Effect
        # - Duplicate Sid
        # - Invalid ARN format
        #

        return result
