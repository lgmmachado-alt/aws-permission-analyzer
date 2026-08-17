"""
AWS Permission Analyzer

Build SimulationRequest objects from PermissionResult.
"""

from __future__ import annotations

from awspa.permission_models import PermissionResult

from .models import SimulationRequest


class SimulationRequestBuilder:
    """
    Converts PermissionResult objects into SimulationRequest objects.
    """

    def build(
        self,
        permissions: list[PermissionResult],
    ) -> list[SimulationRequest]:

        requests: list[SimulationRequest] = []

        for permission in permissions:

            #
            # Apenas permissões realmente utilizadas.
            #
            if not permission.used:
                continue

            #
            # Utiliza as ações realmente observadas.
            # Se não houver evidência, utiliza a permissão original.
            #
            actions = (
                permission.observed_actions
                if permission.observed_actions
                else [permission.action]
            )

            #
            # Nenhum recurso resolvido.
            #
            if not permission.resources:

                for action in actions:
                    requests.append(
                        SimulationRequest(
                            action=action,
                            resource_arn="*",
                        )
                    )

                continue

            #
            # Um request por ação observada e ARN.
            #
            for resource in permission.resources:

                arn = getattr(resource, "arn", None)

                if not arn:
                    continue

                for action in actions:
                    requests.append(
                        SimulationRequest(
                            action=action,
                            resource_arn=arn,
                        )
                    )

        return requests
