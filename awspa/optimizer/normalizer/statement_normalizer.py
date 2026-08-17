"""
Statement normalizer.

Produces a canonical IAM statement representation so that optimizers can
compare statements consistently.
"""

from __future__ import annotations

import copy
from typing import Any


class StatementNormalizer:
    """
    Normalizes IAM policy statements.
    """

    def normalize(self, statement: dict[str, Any]) -> dict[str, Any]:
        """
        Return a normalized copy of an IAM statement.

        Normalizations:
            - Sort Action
            - Remove duplicated Action
            - Sort Resource
            - Remove duplicated Resource

        Args:
            statement: IAM statement.

        Returns:
            Normalized statement.
        """
        normalized = copy.deepcopy(statement)

        normalized["Action"] = self._normalize_list(
            normalized.get("Action")
        )

        normalized["Resource"] = self._normalize_list(
            normalized.get("Resource")
        )

        return normalized

    @staticmethod
    def _normalize_list(value: Any) -> Any:
        """
        Normalize an IAM list field.

        Accepts either:
            - string
            - list[str]
            - None

        Returns:
            Same type normalized.
        """
        if value is None:
            return value

        if isinstance(value, str):
            return value

        if not isinstance(value, list):
            return value

        return sorted(set(value))
