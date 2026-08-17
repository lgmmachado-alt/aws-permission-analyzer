from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class ValidationSeverity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"


class ValidationSource(str, Enum):
    LOCAL = "LOCAL"
    AWS = "AWS"


@dataclass(slots=True)
class ValidationFinding:
    source: ValidationSource
    severity: ValidationSeverity
    code: str
    message: str

    recommendation: str = ""
    documentation: str = ""


@dataclass(slots=True)
class ValidationResult:
    findings: list[ValidationFinding] = field(default_factory=list)

    def add(
        self,
        finding: ValidationFinding,
    ) -> None:
        self.findings.append(finding)

    def merge(
        self,
        other: "ValidationResult",
    ) -> None:
        self.findings.extend(other.findings)

    @property
    def errors(self) -> list[ValidationFinding]:
        return [
            finding
            for finding in self.findings
            if finding.severity == ValidationSeverity.ERROR
        ]

    @property
    def warnings(self) -> list[ValidationFinding]:
        return [
            finding
            for finding in self.findings
            if finding.severity == ValidationSeverity.WARNING
        ]

    @property
    def infos(self) -> list[ValidationFinding]:
        return [
            finding
            for finding in self.findings
            if finding.severity == ValidationSeverity.INFO
        ]

    #
    # Backward compatibility
    #
    @property
    def information(self) -> list[ValidationFinding]:
        return self.infos

    @property
    def is_valid(self) -> bool:
        return not self.errors

    #
    # Backward compatibility
    #
    @property
    def valid(self) -> bool:
        return self.is_valid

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
    def total_findings(self) -> int:
        return len(self.findings)

    def clear(self) -> None:
        self.findings.clear()
