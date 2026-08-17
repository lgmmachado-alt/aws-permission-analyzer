"""
AWS Permission Analyzer

Action Engine.

Utility class for normalizing IAM actions and removing
actions already covered by wildcard permissions.
"""

from __future__ import annotations

from fnmatch import fnmatch


class ActionEngine:
    """
    Utility methods used by legacy optimizers.
    """

    @staticmethod
    def normalize(actions) -> list[str]:
        """
        Normalize actions to a sorted unique list.
        """

        if actions is None:
            return []

        if isinstance(actions, str):
            actions = [actions]

        normalized = sorted(
            {
                action.strip()
                for action in actions
                if action
            }
        )

        return normalized

    # ------------------------------------------------------------------

    @staticmethod
    def remove_redundant(
        actions: list[str],
    ) -> list[str]:
        """
        Remove actions already covered by wildcard permissions.

        Example:

            ec2:*
            ec2:DescribeInstances

        becomes

            ec2:*
        """

        actions = ActionEngine.normalize(actions)

        result: list[str] = []

        for action in actions:

            redundant = False

            for candidate in actions:

                if action == candidate:
                    continue

                if "*" not in candidate:
                    continue

                if fnmatch(action.lower(), candidate.lower()):
                    redundant = True
                    break

            if not redundant:
                result.append(action)

        return sorted(result)

    # ------------------------------------------------------------------

    @staticmethod
    def serialize(
        actions: list[str],
    ):
        """
        Serialize actions preserving AWS IAM format.
        """

        actions = ActionEngine.normalize(actions)

        if not actions:
            return []

        if len(actions) == 1:
            return actions[0]

        return actions
