from __future__ import annotations

from awspa.iam.validator.rules.action_exists_rule import (
    ActionExistsRule,
)
from awspa.iam.validator.rules.resource_rule import (
    ResourceRule,
)
from awspa.iam.validator.rules.wildcard_rule import (
    WildcardRule,
)

from awspa.iam.validator.rules.resource_type_rule import (
    ResourceTypeRule,
)

from awspa.iam.validator.rules.dependent_actions_rule import (
    DependentActionsRule,
)


class RuleRegistry:
    """
    Registro oficial das regras
    de validação IAM.
    """

    @staticmethod
    def default():

        return [

            ActionExistsRule(),

            ResourceRule(),

            WildcardRule(),

            ResourceTypeRule(),

            DependentActionsRule(),

        ]
