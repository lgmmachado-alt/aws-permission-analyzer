from __future__ import annotations

from dataclasses import dataclass, field

from awspa.core.resource import Resource


@dataclass(slots=True)
class ResourceAnalysis:
    """
    Represents the analysis of all resources used by one permission.

    This model contains facts only.
    It does not perform optimizations or recommendations.
    """

    #
    # Raw resources
    #

    resources: list[Resource] = field(default_factory=list)

    #
    # Statistics
    #

    resource_count: int = 0

    #
    # Classification
    #

    services: set[str] = field(default_factory=set)

    resource_types: set[str] = field(default_factory=set)

    regions: set[str] = field(default_factory=set)

    accounts: set[str] = field(default_factory=set)

    #
    # Grouping candidates
    #

    wildcard_candidate: bool = False

    prefix_candidate: bool = False
