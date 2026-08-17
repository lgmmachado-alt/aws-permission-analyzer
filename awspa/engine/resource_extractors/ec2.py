from __future__ import annotations

from .ec2_rules import EC2_RULES
from .rule_based import RuleBasedResourceExtractor


class EC2ResourceExtractor(
    RuleBasedResourceExtractor
):

    def service(
        self,
    ) -> str:

        return "ec2"

    def rules(
        self,
    ) -> dict:

        return EC2_RULES
