"""
AWS Permission Analyzer

Policy Sorter.
"""

from __future__ import annotations


class PolicySorter:
    """
    Sorts an IAMPolicy deterministically.
    """

    def sort(
        self,
        policy,
    ):

        for statement in policy.statements:

            statement.actions = sorted(
                statement.actions
            )

            statement.resources = sorted(
                statement.resources
            )

        policy.statements.sort(

            key=lambda statement: (

                statement.effect,

                tuple(statement.actions),

                tuple(statement.resources),

            )

        )

        return policy
