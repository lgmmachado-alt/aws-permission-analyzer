from __future__ import annotations

from .models import (
    ActionEntry,
    StatementGroup,
)


class StatementCompiler:
    """
    Compila Actions em Statements IAM.

    Regras:

    - Apenas Actions compatíveis são agrupadas.
    - Actions que exigem Resource="*" nunca são misturadas
      com Actions que suportam Resource específico.
    - Quando a AWS não conhece a Action (resource_level=None),
      mas o CloudTrail encontrou recursos, os recursos são
      preservados.
    """

    # ------------------------------------------------------------------

    def compile(
        self,
        actions: list[ActionEntry],
    ) -> list[StatementGroup]:

        grouped: dict[
            tuple,
            StatementGroup,
        ] = {}

        for action in actions:

            wildcard = self._uses_wildcard(action)
            key = self._build_key(action)

            if key not in grouped:

                grouped[key] = StatementGroup(
                    effect=action.effect,
                    wildcard_only=wildcard,
                    resources=(
                        []
                        if wildcard
                        else sorted(
                            action.resources,
                            key=self._resource_sort_key,
                        )
                    ),
                )

            grouped[key].actions.append(
                action.action
            )

        statements = list(grouped.values())

        for statement in statements:
            statement.actions = sorted(set(statement.actions))

        return sorted(
            statements,
            key=self._statement_sort_key,
        )

    # ------------------------------------------------------------------

    @staticmethod
    def _uses_wildcard(
        action: ActionEntry,
    ) -> bool:
        """
        Decide se a Action deve utilizar Resource="*".

        Regras:

        1. resource_level=False
           A AWS confirma que a Action exige wildcard.

        2. Existem recursos observados
           Utiliza os recursos específicos, mesmo quando
           resource_level=None.

        3. Sem recursos observados
           Utiliza wildcard.
        """

        if action.resource_level is False:
            return True

        if action.resources:
            return False

        return True

    # ------------------------------------------------------------------

    def _build_key(
        self,
        action: ActionEntry,
    ) -> tuple:

        if self._uses_wildcard(action):

            return (
                action.effect,
                False,
                (),
                (),
            )

        return (
            action.effect,
            True,
            tuple(sorted(action.resource_types)),
            tuple(
                sorted(
                    resource.arn
                    for resource in action.resources
                )
            ),
        )

    # ------------------------------------------------------------------

    @staticmethod
    def _resource_sort_key(
        resource,
    ):

        return (
            resource.service,
            resource.resource_type,
            resource.resource_id,
            resource.arn,
        )

    # ------------------------------------------------------------------

    @staticmethod
    def _statement_sort_key(
        statement: StatementGroup,
    ):

        return (
            statement.effect,
            statement.wildcard_only,
            tuple(statement.actions),
        )
