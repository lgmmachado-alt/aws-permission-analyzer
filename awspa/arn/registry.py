"""
AWS Permission Analyzer

ARN Extractor Registry.
"""

from __future__ import annotations

from .extractor import ArnExtractor


class ArnRegistry:
    """
    Registry responsible for managing ARN extractors.

    Each resource type must have exactly one extractor.
    """

    def __init__(self) -> None:

        self._extractors: dict[str, ArnExtractor] = {}

    # ------------------------------------------------------------------

    def register(
        self,
        extractor: ArnExtractor,
    ) -> None:
        """
        Register an extractor.

        Raises:
            ValueError if an extractor for the resource type
            is already registered.
        """

        resource_type = extractor.resource_type.lower()

        if not resource_type:
            raise ValueError(
                "Extractor must define resource_type."
            )

        if resource_type in self._extractors:
            raise ValueError(
                f"Extractor already registered for "
                f"'{resource_type}'."
            )

        self._extractors[
            resource_type
        ] = extractor

    # ------------------------------------------------------------------

    def get(
        self,
        resource_type: str,
    ) -> ArnExtractor | None:
        """
        Return extractor for a resource type.
        """

        return self._extractors.get(
            resource_type.lower()
        )

    # ------------------------------------------------------------------

    def registered(
        self,
    ) -> tuple[str, ...]:
        """
        Return registered resource types.
        """

        return tuple(
            sorted(self._extractors.keys())
        )

    # ------------------------------------------------------------------

    def clear(
        self,
    ) -> None:
        """
        Remove all registered extractors.
        """

        self._extractors.clear()
