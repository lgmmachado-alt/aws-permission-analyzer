from __future__ import annotations

from awspa.policy.statement_group import StatementGroup


class StatementOptimizer:
    """
    Optimizes StatementGroups before policy generation.

    Optimizations:

    - Removes groups that are subsets of another group.
    - Merges duplicate groups.
    - Sorts actions/resources for deterministic output.
    """

    def optimize(
        self,
        groups: list[StatementGroup],
    ) -> list[StatementGroup]:

        groups = self._merge_duplicates(groups)
        groups = self._remove_subsets(groups)
        self._sort(groups)

        return groups

    def _merge_duplicates(
        self,
        groups: list[StatementGroup],
    ) -> list[StatementGroup]:

        unique: dict[
            tuple[frozenset[str], frozenset[str]],
            StatementGroup,
        ] = {}

        for group in groups:
            key = (
                frozenset(group.actions),
                frozenset(group.resources),
            )
            unique[key] = group

        return list(unique.values())

    def _remove_subsets(
        self,
        groups: list[StatementGroup],
    ) -> list[StatementGroup]:

        result: list[StatementGroup] = []

        for candidate in groups:

            candidate_actions = set(candidate.actions)
            candidate_resources = set(candidate.resources)

            redundant = False

            for other in groups:

                if candidate is other:
                    continue

                if (
                    len(other.actions) < len(candidate.actions)
                    or len(other.resources) < len(candidate.resources)
                ):
                    continue

                if (
                    candidate_actions.issubset(set(other.actions))
                    and
                    candidate_resources.issubset(set(other.resources))
                ):
                    redundant = True
                    break

            if not redundant:
                result.append(candidate)

        return result

    def _sort(
        self,
        groups: list[StatementGroup],
    ) -> None:

        for group in groups:
            group.actions = sorted(set(group.actions))
            group.resources = sorted(set(group.resources))

        groups.sort(
            key=lambda g: (
                len(g.resources),
                len(g.actions),
                tuple(g.resources),
            )
        )
