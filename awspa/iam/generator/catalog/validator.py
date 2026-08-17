from __future__ import annotations

from ..models.action import Action


class CatalogValidator:

    def validate(
        self,
        actions: list[Action],
    ) -> None:

        names = set()

        for action in actions:

            if not action.action:
                raise ValueError(
                    "Empty action."
                )

            if action.action in names:
                raise ValueError(
                    f"Duplicated action: {action.action}"
                )

            names.add(
                action.action
            )

            if not action.service:
                raise ValueError(
                    action.action
                )

            if not action.access_level:
                raise ValueError(
                    action.action
                )
