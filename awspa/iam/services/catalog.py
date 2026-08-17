from __future__ import annotations

from awspa.iam.models.action_metadata import ActionMetadata
from awspa.iam.services.catalog_loader import CatalogLoader


class ActionCatalog:
    """
    Catálogo de Actions IAM.

    Toda consulta ao catálogo deve ser feita
    através desta classe.
    """

    def __init__(self) -> None:
        self._actions = CatalogLoader().load()

    def all(self) -> list[ActionMetadata]:
        """Retorna todas as actions."""
        return list(self._actions.values())

    def exists(self, action: str) -> bool:
        """Verifica se uma action existe."""
        return action.lower() in self._actions

    def get(self, action: str) -> ActionMetadata:
        """Retorna os metadados de uma action."""

        key = action.lower()

        if key not in self._actions:
            raise KeyError(f"Unknown IAM action: {action}")

        return self._actions[key]

    def supports_resource(self, action: str) -> bool:
        return self.get(action).supports_resource

    def supports_conditions(self, action: str) -> bool:
        return self.get(action).supports_conditions

    def wildcard_only(self, action: str) -> bool:
        return not self.get(action).supports_resource

    def access_level(self, action: str) -> str:
        return self.get(action).access_level

    def service(self, action: str) -> str:
        return self.get(action).service

    def resource_types(self, action: str) -> list[str]:
        return self.get(action).resource_types

    def condition_keys(self, action: str) -> list[str]:
        return self.get(action).condition_keys

    def dependent_actions(self, action: str) -> list[str]:
        return self.get(action).dependent_actions

    def count(self) -> int:
        return len(self._actions)
