from __future__ import annotations

from awspa.resource.resource_resolver import ResourceResolver

from .models import (
    LeastPrivilegePolicy,
    LeastPrivilegeStatistics,
)

from .report import LeastPrivilegeReport
from awspa.recommendations.builder import RecommendationBuilder
from .statement_builder import StatementBuilder
from awspa.output.pipeline import OutputPipeline



class LeastPrivilegeGenerator:
    """
    Generates a Least Privilege IAM Policy from
    observed CloudTrail permissions.
    """

    # ---------------------------------------------------------

    def __init__(self) -> None:
        self._resolver = ResourceResolver()

        #
        # Novo pipeline (ainda não utilizado)
        #
        self._recommendation_builder = RecommendationBuilder()
        self._output_pipeline = OutputPipeline()

        #
        # Pipeline legado
        #
        self._builder = StatementBuilder()

    # ---------------------------------------------------------

    def generate(
        self,
        results,
    ) -> LeastPrivilegePolicy:

        granted = len(results)
        used = 0
        services: set[str] = set()

        #
        # Resolve resources for every permission.
        #
        self._resolver.resolve_all(results)

        used_results = []

        for result in results:

            if not result.used:
                continue

            used += 1

            if ":" in result.action:
                services.add(
                    result.action.split(":", 1)[0]
                )

            used_results.append(result)

        #
        # New pipeline (validation only)
        #
        recommendation = self._recommendation_builder.build(
            used_results
        )

        output = self._output_pipeline.build(
            recommendation
        )

        # Evita warning de variável não utilizada durante a migração.
        _ = output
        statements = self._builder.build_many(
            used_results
        )

        unused = granted - used

        reduction = (
            (unused / granted) * 100
            if granted
            else 0.0
        )

        statistics = LeastPrivilegeStatistics(
            granted=granted,
            used=used,
            unused=unused,
            reduction=reduction,
            generated=len(statements),
            services=len(services),
        )

        return LeastPrivilegePolicy(
            statements=statements,
            statistics=statistics,
        )

    # ---------------------------------------------------------

    def build_report(
        self,
        policy: LeastPrivilegePolicy,
        filename: str,
    ) -> LeastPrivilegeReport:

        MAX_PREVIEW = 15

        actions: list[str] = []

        for statement in policy.statements:
            actions.extend(statement.actions)

        preview = sorted(actions)

        if len(preview) > MAX_PREVIEW:

            preview = (
                preview[:MAX_PREVIEW]
                + [
                    f"... (+{len(preview) - MAX_PREVIEW} ações)"
                ]
            )

        return LeastPrivilegeReport(
            filename=filename,
            statistics=policy.statistics,
            preview=preview,
        )
