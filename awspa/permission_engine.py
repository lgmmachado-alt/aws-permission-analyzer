from __future__ import annotations

import csv

from awspa.evidence.collector import EvidenceCollector
from awspa.permission_matcher import PermissionMatcher
from awspa.permission_models import PermissionResult


class PermissionEngine:

    def __init__(self):

        self.matcher = PermissionMatcher()
        self.collector = EvidenceCollector()

    # ---------------------------------------------------------

    @staticmethod
    def _calculate_risk(
        result: PermissionResult,
    ) -> PermissionResult:

        if result.used:

            result.risk.score = 30
            result.risk.severity = "BAIXO"

            result.recommendation = (
                "Permissão utilizada durante o período analisado."
            )

        else:

            result.risk.score = 90
            result.risk.severity = "ALTO"

            result.recommendation = (
                "Nenhuma evidência de utilização foi encontrada "
                "nos eventos do AWS CloudTrail durante o período "
                "analisado. Avalie a necessidade antes de remover "
                "esta permissão."
            )

        return result

    # ---------------------------------------------------------

    def evaluate(
        self,
        permissions,
        events,
    ):

        self.matcher.build(events)

        results = []

        for permission in permissions:

            result = PermissionResult(
                permission=permission,
            )

            #
            # Preenche usage, events e resources
            #
            self.matcher.apply(result)

            #
            # Coleta evidências
            #
            result.evidence = self.collector.collect(
                result
            )

            #
            # Calcula risco
            #
            self._calculate_risk(result)

            results.append(result)

        return results

    # ---------------------------------------------------------

    def print(
        self,
        results,
    ):

        print()
        print("=" * 70)
        print("RESULTADOS")
        print("=" * 70)

        granted = len(results)

        used = sum(
            1
            for r in results
            if r.used
        )

        unused = granted - used

        print(f"Permissões concedidas : {granted}")
        print(f"Permissões utilizadas : {used}")
        print(f"Sem evidência de uso  : {unused}")

        print()
        print("Primeiras 30 permissões")
        print("-" * 70)

        for item in results[:30]:

            print(
                f"{item.action:<45}"
                f"{'UTILIZADA' if item.used else 'SEM EVIDÊNCIA'}"
            )

    # ---------------------------------------------------------

        # ---------------------------------------------------------

        # ---------------------------------------------------------

    def export_csv(
        self,
        results,
        filename,
    ):

        #
        # Aceita str ou Path
        #
        from pathlib import Path

        filename = Path(filename)

        filename.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8",
        ) as fp:

            writer = csv.writer(fp)

            writer.writerow(
                [
                    "Permissão",
                    "Recurso",
                    "Utilizada",
                    "Ocorrências",
                    "Última Utilização",
                    "Severidade",
                    "Pontuação",
                    "Recomendação",
                ]
            )

            for item in results:

                writer.writerow(
                    [
                        item.action,
                        item.resource,
                        item.used,
                        item.event_count,
                        item.last_used,
                        item.severity,
                        item.score,
                        item.recommendation,
                    ]
                )
