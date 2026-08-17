"""
AWS Permission Analyzer

IAM Action Engine.

Provides helper methods for manipulating IAM action lists.
"""

from __future__ import annotations

from fnmatch import fnmatchcase


class ActionEngine:
    """
    Utility class for IAM action manipulation.

    This class is intentionally stateless so it can be reused by any
    optimizer.
    """

    @staticmethod
    def normalize(actions) -> list[str]:
        """
        Normalize Action into a sorted list without duplicates.
        """

        if actions is None:
            return []

        if isinstance(actions, str):
            actions = [actions]

        return sorted(set(actions))

    @staticmethod
    def split_wildcards(
        actions: list[str],
    ) -> tuple[list[str], list[str]]:
        """
        Split actions into wildcards and specific actions.
        """

        wildcards = []
        specific = []

        for action in ActionEngine.normalize(actions):
            if "*" in action:
                wildcards.append(action)
            else:
                specific.append(action)

        return wildcards, specific

    @staticmethod
    def is_covered(
        action: str,
        wildcard: str,
    ) -> bool:
        """
        Returns True if action is covered by wildcard.
        """

        return fnmatchcase(action, wildcard)

    @classmethod
    def remove_redundant(
        cls,
        actions,
    ) -> list[str]:
        """
        Remove actions already covered by an existing wildcard.

        Example:

            ec2:Describe*
            ec2:DescribeInstances

        becomes

            ec2:Describe*
        """

        normalized = cls.normalize(actions)

        if len(normalized) <= 1:
            return normalized

        wildcards, specific = cls.split_wildcards(
            normalized
        )

        result = list(wildcards)

        for action in specific:

            covered = any(
                cls.is_covered(action, wildcard)
                for wildcard in wildcards
            )

            if not covered:
                result.append(action)

        return sorted(result)

    @staticmethod
    def serialize(actions: list[str]):
        """
        Serialize actions back to IAM format.

        One action -> string

        Multiple actions -> list
        """

        actions = sorted(actions)

        if len(actions) == 1:
            return actions[0]

        return actions
