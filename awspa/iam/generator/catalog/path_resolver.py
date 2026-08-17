"""
CloudTrail resource path resolver.

Resolves CloudTrail JSON paths using the following priority:

1. Explicit action/resource mapping
2. Observed CloudTrail evidence
3. Common resource mapping
4. Automatic resource mapping
5. Empty list
"""

from __future__ import annotations

from .auto_paths import AUTO_PATHS
from .evidence_catalog import EvidenceCatalog
from .resource_paths import COMMON_PATHS, RESOURCE_PATHS


class PathResolver:
    """
    Resolves CloudTrail paths for a resource type.
    """

    def __init__(
        self,
        evidence_catalog: EvidenceCatalog | None = None,
    ) -> None:

        self._evidence_catalog = (
            evidence_catalog
        )

    # ---------------------------------------------------------

    def resolve(
        self,
        *,
        service: str,
        action: str,
        resource_type: str,
    ) -> list[str]:

        #
        # 1. Explicit action/resource mapping.
        #
        paths = RESOURCE_PATHS.get(
            (
                service,
                action,
                resource_type,
            )
        )

        if paths:
            return list(paths)

        #
        # 2. Observed CloudTrail evidence.
        #
        if self._evidence_catalog is not None:

            paths = self._evidence_catalog.paths(
                service=service,
                action=action,
                resource_type=resource_type,
            )

            if paths:
                return paths

        #
        # 3. Common resource mapping.
        #
        paths = COMMON_PATHS.get(
            resource_type,
        )

        if paths:
            return list(paths)

        #
        # 4. Automatic resource mapping.
        #
        paths = AUTO_PATHS.get(
            resource_type,
        )

        if paths:
            return list(paths)

        #
        # 5. No known path.
        #
        return []
