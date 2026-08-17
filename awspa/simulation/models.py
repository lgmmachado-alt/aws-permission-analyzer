"""
AWS Permission Analyzer

Simulation domain models.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class SimulationDecision(str, Enum):
    """
    IAM evaluation decision.
    """

    ALLOWED = "allowed"
    IMPLICIT_DENY = "implicitDeny"
    EXPLICIT_DENY = "explicitDeny"


@dataclass(slots=True, frozen=True)
class SimulationRequest:
    """
    Represents a single IAM simulation request.
    """

    action: str

    resource_arn: str


@dataclass(slots=True, frozen=True)
class SimulationResult:
    """
    Result returned by IAM Policy Simulator.
    """

    action: str

    resource_arn: str

    decision: SimulationDecision

    matched_statements: tuple[str, ...] = ()

    missing_context: tuple[str, ...] = ()


@dataclass(slots=True)
class SimulationStatistics:
    """
    Aggregated simulation statistics.
    """

    total_requests: int = 0

    allowed: int = 0

    implicit_deny: int = 0

    explicit_deny: int = 0

    errors: int = 0

    def register(
        self,
        decision: SimulationDecision,
    ) -> None:

        self.total_requests += 1

        if decision is SimulationDecision.ALLOWED:
            self.allowed += 1

        elif decision is SimulationDecision.IMPLICIT_DENY:
            self.implicit_deny += 1

        elif decision is SimulationDecision.EXPLICIT_DENY:
            self.explicit_deny += 1

    @property
    def confidence(self) -> float:

        if self.total_requests == 0:
            return 0.0

        return (
            self.allowed
            / self.total_requests
        ) * 100.0


@dataclass(slots=True)
class SimulationSummary:
    """
    Final simulation report.
    """

    results: list[SimulationResult] = field(
        default_factory=list
    )

    statistics: SimulationStatistics = field(
        default_factory=SimulationStatistics
    )

    def add(
        self,
        result: SimulationResult,
    ) -> None:

        self.results.append(result)

        self.statistics.register(
            result.decision
        )
