from __future__ import annotations

from datetime import datetime

from .executive_summary import ExecutiveSummaryEngine
from .models import (
    AnalysisScope,
    AnalysisTarget,
    DashboardSummary,
)


class ReportBuilder:

    def __init__(self):
        self.executive = ExecutiveSummaryEngine()

    # ------------------------------------------------------------------

    def build(
        self,
        identity,
        profile,
        analysis_days,
        cloudtrail_events,
        results,
        findings,
        governance,
        least_privilege,
        least_privilege_document,
        validation,
    ):

        #
        # Analysis Target
        #
        analysis = AnalysisTarget(
            username=identity.username,
            profile=profile,
            account_id=identity.account_id,
            arn=identity.arn,
            generated_at=datetime.now(),
            cloudtrail_events=cloudtrail_events,
            analysis_window=(
                "Último dia"
                if analysis_days == 1
                else f"Últimos {analysis_days} dias"
            ),
        )

        #
        # Dashboard
        #
        summary = DashboardSummary.from_results(
            results,
            cloudtrail_events,
        )

        #
        # Least Privilege Summary
        #
        granted = len(results)

        used = sum(
            1
            for result in results
            if result.usage.used
        )

        unused = granted - used

        #
        # Least Privilege pode ser:
        #   - RecommendationPolicy
        #   - IAMPolicy
        #   - PolicyDocument (dict)
        #
        if isinstance(least_privilege, dict):

            statements = least_privilege.get(
                "Statement",
                [],
            )

            if isinstance(statements, dict):
                statements = [statements]

            #
            # Cada Action representa uma permissão.
            #
            generated = sum(
                len(
                    statement.get("Action", [])
                    if isinstance(
                        statement.get("Action", []),
                        list,
                    )
                    else [statement.get("Action")]
                )
                for statement in statements
                if statement.get("Action")
            )

            services = len(
                {
                    action.split(":")[0]
                    for statement in statements
                    for action in (
                        statement.get("Action", [])
                        if isinstance(
                            statement.get("Action", []),
                            list,
                        )
                        else [statement.get("Action")]
                    )
                    if action
                }
            )

        else:

            #
            # Cada Action representa uma permissão.
            #
            generated = sum(
                len(statement.actions)
                for statement in least_privilege.statements
            )

            services = len(
                {
                    action.split(":")[0]
                    for statement in least_privilege.statements
                    for action in statement.actions
                }
            )

        #
        # A redução representa as permissões concedidas
        # que não apresentaram evidência de uso.
        #
        # Exemplo:
        #
        #   190 concedidas
        #    53 utilizadas
        #   137 sem evidência
        #
        #   137 / 190 = 72,1%
        #
        reduction = (
            (unused / granted) * 100
            if granted
            else 0.0
        )

        least_privilege_summary = {
            "granted": granted,
            "used": used,
            "unused": unused,
            "generated": generated,
            "services": services,
            "reduction": reduction,
        }

        #
        # Executive Summary
        #
        executive = self.executive.build(
            analysis,
            summary,
        )

        #
        # Analysis Scope
        #
        scope = AnalysisScope(
            analysis_window=analysis.analysis_window,
            cloudtrail_events=analysis.cloudtrail_events,
            granted=granted,
            used=used,
            unused=unused,
            services=services,
        )

        #
        # Context
        #
        return {

            # Identificação da análise
            "analysis": analysis,

            # Escopo da análise
            "analysis_scope": scope,

            # Dashboard
            "summary": summary,

            # Resumo Executivo
            "executive": executive,

            # Permissões
            "results": results,

            # Findings
            "findings": findings,

            # Governança
            "governance": governance,

            # RecommendationPolicy
            "least_privilege": least_privilege,

            # IAM Policy serializada
            "least_privilege_document": least_privilege_document,

            # ViewModel utilizado pelos templates HTML
            "least_privilege_summary": least_privilege_summary,

            "validation": validation,
        }
