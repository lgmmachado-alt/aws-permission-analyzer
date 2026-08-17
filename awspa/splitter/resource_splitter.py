"""
Resource splitting utilities.
"""

from __future__ import annotations


class ResourceSplitter:
    """
    Splits resources into ordered groups.
    """

    def split(
        self,
        resources: list[str],
        first_size: int,
    ) -> tuple[list[str], list[str]]:
        """
        Split resources into two ordered groups.

        The first group receives ``first_size`` resources.
        The second group receives the remainder.
        """

        if first_size <= 0:
            raise ValueError(
                "first_size must be greater than zero."
            )

        if first_size >= len(resources):
            return list(resources), []

        return (
            list(resources[:first_size]),
            list(resources[first_size:]),
        )

    def split_evenly(
        self,
        resources: list[str],
    ) -> tuple[list[str], list[str]]:
        """
        Split resources into two balanced groups.
        """

        if len(resources) < 2:
            return list(resources), []

        midpoint = len(resources) // 2

        return self.split(
            resources,
            midpoint,
        )
