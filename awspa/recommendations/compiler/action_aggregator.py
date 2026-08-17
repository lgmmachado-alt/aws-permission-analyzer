"""
Action Aggregator.

Aggregates ActionEntry objects that represent the same IAM action,
merging all observed resources into a single ActionEntry.
"""

from __future__ import annotations

from .models import (
    ActionEntry,
    ResourceEntry,
)


class ActionAggregator:
    """
    Merge ActionEntry objects by (effect, action).

    Resources are deduplicated by ARN while preserving the first
    observed metadata.
    """

    def aggregate(
        self,
        actions: list[ActionEntry],
    ) -> list[ActionEntry]:

        grouped: dict[
            tuple[str, str],
            ActionEntry,
        ] = {}

        for action in actions:

            key = (
                action.effect,
                action.action,
            )

            current = grouped.get(key)

            if current is None:

                grouped[key] = ActionEntry(
                    action=action.action,
                    effect=action.effect,
                    resources=[],
                    resource_level=action.resource_level,
                    resource_types=list(action.resource_types),
                    access_level=action.access_level,
                )

                current = grouped[key]

            #
            # Merge resources
            #
            existing = {
                resource.arn
                for resource in current.resources
            }

            for resource in action.resources:

                if resource.arn in existing:
                    continue

                current.resources.append(
                    ResourceEntry(
                        arn=resource.arn,
                        service=resource.service,
                        resource_type=resource.resource_type,
                        resource_id=resource.resource_id,
                    )
                )

                existing.add(
                    resource.arn
                )

            #
            # Merge metadata
            #
            current.resource_types = sorted(
                set(current.resource_types)
                | set(action.resource_types)
            )

            if (
                current.resource_level is None
                and action.resource_level is not None
            ):
                current.resource_level = (
                    action.resource_level
                )

            if (
                not current.access_level
                and action.access_level
            ):
                current.access_level = (
                    action.access_level
                )

        return sorted(
            grouped.values(),
            key=lambda item: (
                item.effect,
                item.action,
            ),
        )

        print()
        print("=" * 70)
        print("ACTION AGGREGATOR")
        print("=" * 70)
        print(f"Input Actions..... {len(actions)}")
        print(f"Output Actions.... {len(grouped)}")
        print(f"Reduction......... {len(actions)-len(grouped)}")
        print("=" * 70)
