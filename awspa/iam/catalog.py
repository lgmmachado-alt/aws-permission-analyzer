"""
AWS Permission Analyzer

Read-only interface for the IAM action catalog.
"""

from __future__ import annotations

import json
from functools import cached_property
from pathlib import Path

from awspa.iam.models.catalog_action import (
    CatalogAction,
    ResourceType,
)


class ActionCatalog:
    """
    Read-only IAM Action Catalog.
    """

    def __init__(
        self,
        catalog_file: Path | None = None,
    ) -> None:

        if catalog_file is None:

            catalog_file = (
                Path(__file__).parent
                / "data"
                / "actions.json"
            )

        self._catalog_file = catalog_file

    # ------------------------------------------------------------------

    @cached_property
    def _catalog(self) -> dict[str, CatalogAction]:

        with self._catalog_file.open(
            "r",
            encoding="utf-8",
        ) as fp:

            actions = json.load(fp)

        catalog: dict[str, CatalogAction] = {}

        for item in actions:

            resources = [
                ResourceType(
                    name=resource["name"],
                    arn_pattern=resource["arn_pattern"],
                    builder=resource.get("builder"),
                    paths=resource.get("paths", []),
                )
                for resource in item.get(
                    "resource_types",
                    []
                )
            ]

            action = CatalogAction(
                action=item["action"],
                service=item["service"],
                access_level=item.get("access_level"),
                supports_resource=item.get(
                    "supports_resource",
                    False,
                ),
                resource_types=resources,
                supports_conditions=item.get(
                    "supports_conditions",
                    False,
                ),
                condition_keys=item.get(
                    "condition_keys",
                    [],
                ),
                dependent_actions=item.get(
                    "dependent_actions",
                    [],
                ),
                description=item.get(
                    "description",
                ),
            )

            catalog[action.action] = action

        return catalog

    # ------------------------------------------------------------------

    def exists(
        self,
        permission: str,
    ) -> bool:

        return permission in self._catalog

    # ------------------------------------------------------------------

    def get(
        self,
        permission: str,
    ) -> CatalogAction | None:

        action = self._catalog.get(permission)

        if action is not None:
            return action

        permission = permission.strip()

        action = self._catalog.get(permission)

        if action is not None:
            return action

        permission_lower = permission.lower()

        for name, action in self._catalog.items():
            if name.lower() == permission_lower:
                return action

        return None

    # ------------------------------------------------------------------

    def resource_types(
        self,
        permission: str,
    ) -> list[ResourceType]:

        action = self.get(permission)

        if action is None:
            return []

        return action.resource_types

    # ------------------------------------------------------------------

    def dependent_actions(
        self,
        permission: str,
    ) -> list[str]:

        action = self.get(permission)

        if action is None:
            return []

        return action.dependent_actions

    # ------------------------------------------------------------------

    def condition_keys(
        self,
        permission: str,
    ) -> list[str]:

        action = self.get(permission)

        if action is None:
            return []

        return action.condition_keys
