from __future__ import annotations

from .iam_rules import IAM_RULES
from .rule_based import RuleBasedResourceExtractor


class IAMResourceExtractor(
    RuleBasedResourceExtractor
):

    def service(
        self,
    ) -> str:

        return "iam"

    def rules(
        self,
    ) -> dict[str, dict[str, str]]:

        return IAM_RULES
