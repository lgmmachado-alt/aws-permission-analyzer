"""
AWS Permission Analyzer

ARN Builder Registry.
"""

from __future__ import annotations

import inspect
from collections.abc import Callable


class BuilderRegistry:
    """
    Registry responsible for ARN builders.

    All builders exposed by this registry use the same
    public contract:

        builder(
            region=...,
            account_id=...,
            identifier=...,
        )

    The registry adapts legacy builders whose identifier
    parameter has a resource-specific name, such as:

        instance_id
        image_id
        volume_id
        security_group_id
    """

    def __init__(self) -> None:

        self._builders: dict[
            str,
            Callable[..., str],
        ] = {}

    # ------------------------------------------------------------------

    def register(
        self,
        name: str,
        builder: Callable[..., str],
    ) -> None:

        key = name.lower()

        if key in self._builders:
            raise ValueError(
                f"Builder '{name}' already registered."
            )

        self._builders[key] = self._adapt(
            builder,
        )

    # ------------------------------------------------------------------

    def get(
        self,
        name: str,
    ) -> Callable[..., str]:

        key = name.lower()

        if key not in self._builders:
            raise KeyError(
                f"Builder '{name}' not registered."
            )

        return self._builders[key]

    # ------------------------------------------------------------------

    def exists(
        self,
        name: str,
    ) -> bool:

        return name.lower() in self._builders

    # ------------------------------------------------------------------

    def registered(
        self,
    ) -> tuple[str, ...]:

        return tuple(
            sorted(
                self._builders.keys()
            )
        )

    # ------------------------------------------------------------------

    def register_all(
        self,
        builders: dict[str, Callable[..., str]],
    ) -> None:

        for name, builder in builders.items():

            self.register(
                name,
                builder,
            )

    # ------------------------------------------------------------------

    @staticmethod
    def _adapt(
        builder: Callable[..., str],
    ) -> Callable[..., str]:

        signature = inspect.signature(
            builder,
        )

        parameters = signature.parameters

        if "identifier" in parameters:

            return builder

        identifier_parameter = next(
            (
                parameter
                for parameter in parameters.values()
                if parameter.name
                not in {
                    "region",
                    "account_id",
                }
                and parameter.kind
                in {
                    inspect.Parameter.POSITIONAL_OR_KEYWORD,
                    inspect.Parameter.KEYWORD_ONLY,
                }
            ),
            None,
        )

        if identifier_parameter is None:

            raise TypeError(
                "ARN builder must define an "
                "identifier parameter."
            )

        parameter_name = (
            identifier_parameter.name
        )

        def adapted(
            *,
            region: str,
            account_id: str,
            identifier: str,
        ) -> str:

            return builder(
                region=region,
                account_id=account_id,
                **{
                    parameter_name: identifier,
                },
            )

        return adapted
