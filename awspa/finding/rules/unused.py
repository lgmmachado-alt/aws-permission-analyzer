from __future__ import annotations

from ..base_rule import FindingRule
from ..models import Finding


class UnusedPermissionsRule(FindingRule):

    def evaluate(
        self,
        results,
    ) -> list[Finding]:

        unused = sum(

            1

            for result in results

            if not result.used

        )

        if unused == 0:

            return []

        return [

        Finding(

            severity="HIGH",

            icon="🔴",

            category="Least Privilege",

            title=f"{unused} permissões sem evidência de uso",

            description=(

                "As permissões concedidas não foram "

                "observadas durante o período analisado "

                "no CloudTrail."

            ),

            recommendation=(

                "Revise a política Least Privilege gerada "

                "antes de remover as permissões."

            ),

        )

    ]
