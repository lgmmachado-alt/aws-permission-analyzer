from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


# ======================================================================
# Analysis Target
# ======================================================================

@dataclass(slots=True)
class AnalysisTarget:
    """Informações da identidade analisada."""

    username: str
    profile: str
    account_id: str
    arn: str
    generated_at: datetime

    cloudtrail_events: int

    analysis_window: str = ""
    account_alias: str = ""


# ======================================================================
# Analysis Scope
# ======================================================================

@dataclass(slots=True)
class AnalysisScope:
    """Resumo do escopo utilizado na análise."""

    analysis_window: str

    cloudtrail_events: int

    granted: int

    used: int

    unused: int

    services: int


# ======================================================================
# Executive Summary
# ======================================================================

@dataclass(slots=True)
class ExecutiveSummary:
    """Resumo executivo apresentado no relatório."""

    title: str

    paragraphs: list[str]


# ======================================================================
# Dashboard
# ======================================================================

@dataclass(slots=True)
class DashboardCard:
    """Card exibido no dashboard."""

    title: str

    value: str

    subtitle: str = ""

    color: str = "blue"


@dataclass(slots=True)
class DashboardSummary:
    """Resumo utilizado pelo dashboard."""

    generated_at: datetime

    granted: int

    used: int

    unused: int

    reduction: float

    # Preparado para a Sprint 1.1
    # Ainda não é utilizado pela engine.
    confidence_score: float = 0.0

    cards: list[DashboardCard] = field(
        default_factory=list
    )

    # ---------------------------------------------------------

    @classmethod
    def from_results(
        cls,
        results,
        cloudtrail_events: int,
    ):

        granted = len(results)

        used = sum(
            1
            for r in results
            if r.usage.used
        )

        unused = granted - used

        reduction = (
            (unused / granted) * 100
            if granted
            else 0.0
        )

        summary = cls(

            generated_at=datetime.now(),

            granted=granted,

            used=used,

            unused=unused,

            reduction=reduction,

        )

        summary.cards = [

            DashboardCard(

                title="Permissões\nConcedidas",

                value=str(granted),

                color="blue",

            ),

            DashboardCard(

                title="Permissões\nUtilizadas",

                value=str(used),

                color="green",

            ),

            DashboardCard(

                title="Sem Evidência\nde Uso",

                value=str(unused),

                color="orange",

            ),

            DashboardCard(

                title="Redução\nEstimada",

                value=f"{reduction:.1f}%",

                color="cyan",

            ),

            DashboardCard(

                title="Eventos\nAWS CloudTrail",

                value=f"{cloudtrail_events:,}".replace(",", "."),

                color="purple",

            ),

        ]

        return summary
