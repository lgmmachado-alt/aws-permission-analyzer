"""
AWS Permission Analyzer

Action Resource Normalizer.
"""

from __future__ import annotations

from awspa.output.models import IAMStatement


class ActionResourceNormalizer:
    """
    Normalizes IAM Statements according to
    AWS IAM semantics.

    This component knows AWS-specific rules
    that cannot be inferred from CloudTrail.
    """

    #
    # Actions that currently require
    # Resource="*" until we have enough
    # evidence to restrict them.
    #
    GLOBAL_RESOURCE_ACTIONS = {

        "iam:PassRole",

        "iam:CreateServiceLinkedRole",

    }

    def normalize(
        self,
        statement: IAMStatement,
    ) -> IAMStatement:

        #
        # No actions.
        #
        if not statement.actions:
            return statement

        actions = set(statement.actions)

        #
        # Force global resource.
        #
        if actions & self.GLOBAL_RESOURCE_ACTIONS:

            statement.resources = ["*"]

        #
        # Remove duplicated resources.
        #
        statement.resources = sorted(
            set(statement.resources)
        )

        return statement
