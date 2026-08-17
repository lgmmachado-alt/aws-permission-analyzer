"""
AWS Permission Analyzer

Recommendation Engine
"""

from __future__ import annotations

from awspa.permission_models import PermissionResult


class RecommendationEngine:
    """
    Calcula automaticamente a recomendação para
    uma permissão.
    """

    # ---------------------------------------------------------

    def evaluate(
        self,
        result: PermissionResult,
    ) -> str:

        #
        # Permissão utilizada.
        #

        if result.used:
            return "KEEP"

        score = result.score

        #
        # Alto risco.
        #

        if score >= 90:
            return "REMOVE"

        #
        # Médio risco.
        #

        if score >= 60:
            return "REVIEW"

        #
        # Baixo risco.
        #

        return "KEEP"
