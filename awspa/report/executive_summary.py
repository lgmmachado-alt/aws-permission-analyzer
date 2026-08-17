from __future__ import annotations

from .models import (
    AnalysisTarget,
    DashboardSummary,
    ExecutiveSummary,
)


class ExecutiveSummaryEngine:

    def build(
        self,
        analysis: AnalysisTarget,
        summary: DashboardSummary,
    ) -> ExecutiveSummary:

        paragraphs = [

            (
                "A identidade analisada foi avaliada com base nas "
                "permissões IAM concedidas e nas evidências de uso "
                "registradas no AWS CloudTrail durante a janela de "
                "análise selecionada."
            ),

            (
                "Os resultados indicam oportunidades para aplicação "
                "do princípio do Menor Privilégio, reduzindo a "
                "superfície de ataque e simplificando a governança "
                "das permissões sem impactar as atividades "
                "efetivamente observadas."
            ),

        ]

        if summary.reduction >= 90:

            paragraphs.append(

                "Foi identificado um elevado potencial de otimização "
                "das permissões concedidas. Recomenda-se validar "
                "cuidadosamente a política IAM de Menor Privilégio "
                "gerada pela ferramenta antes de sua aplicação em "
                "ambientes de produção."

            )

        elif summary.reduction >= 50:

            paragraphs.append(

                "Foi identificado um potencial significativo de "
                "redução das permissões concedidas. Recomenda-se "
                "avaliar a política IAM proposta e executar sua "
                "implantação de forma gradual, acompanhando os "
                "eventuais impactos operacionais."

            )

        else:

            paragraphs.append(

                "As permissões concedidas demonstram boa aderência "
                "às atividades observadas durante o período "
                "analisado, indicando baixo potencial de redução "
                "adicional sem necessidade de validações mais "
                "aprofundadas."

            )

        return ExecutiveSummary(

            title="Resumo Executivo",

            paragraphs=paragraphs,

        )
