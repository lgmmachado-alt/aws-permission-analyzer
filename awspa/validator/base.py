"""
Base validator.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .models import ValidationResult


class Validator(ABC):

    name: str = "Validator"

    priority: int = 100

    @abstractmethod
    def validate(
        self,
        policy: PolicyDocument,
    ) -> ValidationResult:
        raise NotImplementedError
