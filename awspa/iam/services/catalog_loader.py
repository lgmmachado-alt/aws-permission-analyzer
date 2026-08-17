from __future__ import annotations

import json
from pathlib import Path

from awspa.iam.models.action_metadata import ActionMetadata
from awspa.iam.models.resource_type_metadata import (
    ResourceTypeMetadata,
)


class CatalogLoader:
    """
    Responsável por carregar o catálogo
    de Actions IAM.
    """

    def __init__(
        self,
        catalog_file: Path | None = None,
    ) -> None:

        if catalog_file is None:
            catalog_file = (
                Path(__file__)
                .parent.parent
                / "data"
                / "actions.json"
            )

        self._catalog_file = catalog_file

    def load(self) -> dict[str, ActionMetadata]:
        """
        Carrega o catálogo completo.
        """

        with self._catalog_file.open(
            encoding="utf-8",
        ) as fp:

            data = json.load(fp)

        actions: dict[str, ActionMetadata] = {}

        for item in data:

            resource_types = [
                ResourceTypeMetadata(
                    name=resource["name"],
                    arn_pattern=resource["arn_pattern"],
                )
                for resource in item.get(
                    "resource_types",
                    [],
                )
            ]

            metadata = ActionMetadata(
                action=item["action"],
                service=item["service"],
                access_level=item["access_level"],
                supports_resource=item.get(
                    "supports_resource",
                    False,
                ),
                resource_types=resource_types,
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
                    "",
                ),
            )

            actions[
                metadata.action.lower()
            ] = metadata

        return actions
