"""
Resource Deduplicator.

Removes duplicated resources from every ActionEntry before the
StatementCompiler runs.
"""

from __future__ import annotations

from .models import (
    ActionEntry,
    ResourceEntry,
)


class ResourceDeduplicator:
    """
    Deduplicate ResourceEntry objects inside ActionEntry.

    Preserves insertion order.
    """

    def deduplicate(
        self,
        actions: list[ActionEntry],
    ) -> list[ActionEntry]:

        for action in actions:

            unique: dict[str, ResourceEntry] = {}

            for resource in action.resources:

                unique.setdefault(
                    resource.arn,
                    resource,
                )

            action.resources = list(
                unique.values()
            )

        return actions
