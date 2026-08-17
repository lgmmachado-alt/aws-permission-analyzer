from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from awspa.iam_action_metadata import IAMActionMetadata
from awspa.policy.statement_aggregator import StatementGroup

from pathlib import Path

print("=" * 80)
print("USANDO METADATA SPLITTER:")
print(Path(__file__).resolve())
print("=" * 80)


class MetadataStatementSplitter:
    """
    Split StatementGroups according to IAM metadata.

    Actions that do not support resource-level permissions are moved
    to a dedicated StatementGroup using Resource="*".
    """

    def __init__(
        self,
        metadata: IAMActionMetadata | None = None,
    ) -> None:
        self._metadata = metadata or IAMActionMetadata()

    def split(
        self,
        groups: Iterable[StatementGroup],
    ) -> list[StatementGroup]:

        print("\n========== METADATA STATEMENT SPLITTER ==========\n")

        result: list[StatementGroup] = []

        for group in groups:
            result.extend(self._split_group(group))

        print(
            f"\n========== SPLITTER FINALIZADO ({len(result)} grupos) ==========\n"
        )

        return result

    def _split_group(
        self,
        group: StatementGroup,
    ) -> list[StatementGroup]:

        buckets: dict[tuple[bool, tuple[str, ...]], list[str]] = defaultdict(list)

        for action in sorted(group.actions):

            supports_resource = self._metadata.supports_resource_level(action)

            print(
                f"[METADATA] "
                f"{action:<45} "
                f"supports_resource={supports_resource}"
            )

            resources = (
                tuple(sorted(group.resources))
                if supports_resource
                else ("*",)
            )

            key = (
                supports_resource,
                resources,
            )

            buckets[key].append(action)

        split_groups: list[StatementGroup] = []

        for (_, resources), actions in buckets.items():

            print(
                f"[GROUP] "
                f"actions={len(actions):>3} "
                f"resources={resources}"
            )

            split_groups.append(
                StatementGroup(
                    actions=set(actions),
                    resources=set(resources),
                )
            )

        return split_groups
