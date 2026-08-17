from __future__ import annotations

from awspa.iam.catalog import ActionCatalog
from .models import ActionEntry


class MetadataResolver:
    """
    Enriquece ActionEntry com metadados do catálogo IAM.
    """

    def __init__(self) -> None:
        self._catalog = ActionCatalog()

    # ---------------------------------------------------------

    def resolve(
        self,
        actions: list[ActionEntry],
    ) -> list[ActionEntry]:

        print("\n================ METADATA =================")

        missing = 0

        for action in actions:

            metadata = self._catalog.get(action.action)

            if metadata is None:

                print(f"NOT FOUND : {action.action}")

                action.resource_level = False
                action.resource_types = []
                action.access_level = ""

                missing += 1
                continue

            action.resource_level = metadata.supports_resource

            action.resource_types = [
                resource.name
                for resource in metadata.resource_types
            ]

            action.access_level = metadata.access_level or ""

            print(
                f"{action.action:45}"
                f" ResourceLevel={action.resource_level}"
                f" Resources={len(action.resources)}"
            )

        print()
        print(f"Metadata missing: {missing}")
        print()

        return actions
