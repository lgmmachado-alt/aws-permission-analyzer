from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ValidationIssue:
    """
    Representa um problema encontrado durante
    a validação de uma política IAM.
    """

    code: str
    message: str
    severity: str

    statement: int | None = None
    action: str | None = None

    recommendation: str | None = None

    def is_error(self) -> bool:
        return self.severity.upper() == "ERROR"

    def is_warning(self) -> bool:
        return self.severity.upper() == "WARNING"

    def is_info(self) -> bool:
        return self.severity.upper() == "INFO"

    @property
    def has_recommendation(self) -> bool:
        return self.recommendation is not None

    def __str__(self) -> str:
        location = (
            f"Statement {self.statement}"
            if self.statement is not None
            else "Policy"
        )

        if self.action:
            location += f" ({self.action})"

        return (
            f"[{self.severity}] "
            f"{self.code}: "
            f"{self.message} "
            f"at {location}"
        )
