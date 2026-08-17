from __future__ import annotations

from abc import ABC, abstractmethod

from awspa.iam.services.catalog import ActionCatalog
from awspa.iam.validator.validation_result import ValidationResult


class ValidationRule(ABC):
    """
    Interface base para todas as regras
    de validação IAM.
    """

    @abstractmethod
    def validate(
        self,
        statement: dict,
        index: int,
        result: ValidationResult,
        catalog: ActionCatalog,
    ) -> None:
        """
        Executa a validação de um Statement.
        """
        raise NotImplementedError
