from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from .models import ValidationResult


class PolicyValidator(ABC):
    """
    Base contract for every IAM policy validator.

    Implementations may perform local validation,
    AWS Access Analyzer validation or any future
    validation provider.
    """

    @abstractmethod
    def validate(
        self,
        policy: dict[str, Any],
    ) -> ValidationResult:
        """
        Validate an IAM policy document.

        Parameters
        ----------
        policy
            IAM Policy represented as a Python dictionary.

        Returns
        -------
        ValidationResult
            Validation findings.
        """
        ...
