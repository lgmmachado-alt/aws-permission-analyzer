from __future__ import annotations

from dataclasses import dataclass, field

from awspa.iam.validator.validation_issue import ValidationIssue


@dataclass(slots=True)
class ValidationResult:
    """
    Resultado da validação de uma política IAM.
    """

    issues: list[ValidationIssue] = field(default_factory=list)

    def add(self, issue: ValidationIssue) -> None:
        self.issues.append(issue)

    @property
    def valid(self) -> bool:
        return not any(issue.is_error() for issue in self.issues)

    @property
    def errors(self) -> list[ValidationIssue]:
        return [
            issue
            for issue in self.issues
            if issue.is_error()
        ]

    @property
    def warnings(self) -> list[ValidationIssue]:
        return [
            issue
            for issue in self.issues
            if issue.is_warning()
        ]

    @property
    def infos(self) -> list[ValidationIssue]:
        return [
            issue
            for issue in self.issues
            if issue.is_info()
        ]

    @property
    def error_count(self) -> int:
        return len(self.errors)

    @property
    def warning_count(self) -> int:
        return len(self.warnings)

    @property
    def info_count(self) -> int:
        return len(self.infos)

    @property
    def issue_count(self) -> int:
        return len(self.issues)

    def __bool__(self) -> bool:
        return self.valid
