from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class Severity(Enum):
    INFO = "INFO"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


@dataclass(slots=True)
class OptimizationSuggestion:
    optimizer: str
    title: str
    description: str
    severity: Severity = Severity.INFO
    before: Any = None
    after: Any = None


@dataclass(slots=True)
class OptimizationResult:
    policy: dict
    changed: bool = False
    suggestions: list[OptimizationSuggestion] = field(default_factory=list)

    def add(self, suggestion: OptimizationSuggestion) -> None:
        self.suggestions.append(suggestion)
        self.changed = True
