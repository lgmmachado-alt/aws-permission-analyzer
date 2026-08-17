"""
AWS Permission Analyzer

Recommendation domain models.
"""

from __future__ import annotations

from dataclasses import dataclass, field


# ======================================================================
# Resource Recommendation
# ======================================================================

@dataclass(slots=True)
class RecommendationResource:
    """
    Recurso utilizado pela recomendação.
    """

    service: str
    resource_type: str
    resource_id: str
    arn: str


# ======================================================================
# Statement Recommendation
# ======================================================================

@dataclass(slots=True)
class RecommendationStatement:
    """
    Representa um Statement de uma política IAM.
    """

    effect: str

    actions: list[str] = field(
        default_factory=list
    )

    resources: list[RecommendationResource] = field(
        default_factory=list
    )

    wildcard_only: bool = False


# ======================================================================
# Recommendation Policy
# ======================================================================

@dataclass(slots=True)
class RecommendationPolicy:
    """
    Modelo de domínio independente do formato de saída.
    """

    version: str = "2012-10-17"

    statements: list[
        RecommendationStatement
    ] = field(
        default_factory=list
    )
