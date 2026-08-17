from __future__ import annotations

from awspa.permission_models import PermissionResult

from .models import (
    ActionEntry,
    ResourceEntry,
)


class ActionCollector:
    """
    Converte PermissionResults em ActionEntry.

    Apenas permissões utilizadas são consideradas.
    """

    # ---------------------------------------------------------

    def collect(
        self,
        results: list[PermissionResult],
    ) -> list[ActionEntry]:

        actions: list[ActionEntry] = []

        for result in results:

            if not result.used:
                continue

            observed = (
                result.observed_actions
                or [result.action]
            )

            resources = self._resources(
                result.resources
            )

            for action in sorted(set(observed)):

                actions.append(
                    ActionEntry(
                        action=action,
                        effect=result.effect,
                        resources=resources.copy(),
                    )
                )

        return actions

    # ---------------------------------------------------------

    @staticmethod
    def _resources(
        resources,
    ) -> list[ResourceEntry]:

        entries: list[
            ResourceEntry
        ] = []

        for resource in resources:

            entries.append(
                ResourceEntry(
                    arn=resource.arn,
                    service=resource.service,
                    resource_type=resource.resource_type,
                    resource_id=resource.resource_id,
                )
            )

        return entries
