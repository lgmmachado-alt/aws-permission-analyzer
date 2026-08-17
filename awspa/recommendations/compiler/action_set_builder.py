"""
AWS Permission Analyzer

Builds Action Sets from Resource Index.
"""

from __future__ import annotations

from collections import defaultdict


class ActionSetBuilder:
    """
    Converts

        Resource
            ↓
        Actions

    into

        Actions
            ↓
        Resources
    """

    def build(
        self,
        resource_index: dict[
            tuple,
            set[str],
        ],
    ) -> dict[
        tuple,
        list[str],
    ]:

        grouped: dict[
            tuple,
            list[str],
        ] = defaultdict(list)

        for (
            key,
            actions,
        ) in resource_index.items():

            resource_arn, effect = key

            #
            # Wildcard bucket
            #
            if resource_arn == "__wildcard__":

                grouped[
                    (
                        effect,
                        True,
                        tuple(sorted(actions)),
                    )
                ]

                continue

            grouped[
                (
                    effect,
                    False,
                    tuple(sorted(actions)),
                )
            ].append(
                resource_arn
            )

        return dict(grouped)
