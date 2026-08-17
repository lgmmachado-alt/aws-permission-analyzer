"""
AWS Permission Analyzer

Indexes resources by the actions that use them.
"""

from __future__ import annotations

from collections import defaultdict

from awspa.resource.models import Resource

from .models import ActionEntry


class ResourceIndex:
    """
    Builds two structures.

    Resource Index

        Resource ARN
            ↓
        Actions

    Resource Lookup

        Resource ARN
            ↓
        Resource
    """

    def build(
        self,
        actions: list[ActionEntry],
    ) -> tuple[
        dict[tuple, set[str]],
        dict[str, Resource],
    ]:

        index: dict[
            tuple,
            set[str],
        ] = defaultdict(set)

        lookup: dict[
            str,
            Resource,
        ] = {}

        for action in actions:

            #
            # Wildcard actions
            #
            if (
                action.resource_level is False
                or not action.resources
            ):

                key = (
                    "__wildcard__",
                    action.effect,
                )

                index[key].add(
                    action.action,
                )

                continue

            #
            # Resource-specific actions
            #
            for resource in action.resources:

                lookup[
                    resource.arn
                ] = resource

                key = (
                    resource.arn,
                    action.effect,
                )

                index[key].add(
                    action.action,
                )

        return (
            dict(index),
            lookup,
        )
