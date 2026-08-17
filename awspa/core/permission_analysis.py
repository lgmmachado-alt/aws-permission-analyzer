from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from awspa.analysis.resource_analysis import ResourceAnalysis
from awspa.core.observed_action import ObservedAction


@dataclass(slots=True)
class PermissionAnalysis:
    """
    Represents the complete analysis of one IAM permission.

    This model stores evidence collected from CloudTrail.
    Analysis engines enrich this object with facts only.
    """

    #
    # Permission
    #

    permission: str

    #
    # Raw observations
    #

    observations: list[ObservedAction] = field(default_factory=list)

    #
    # Statistics
    #

    event_count: int = 0
    distinct_days: int = 0

    first_seen: datetime | None = None
    last_seen: datetime | None = None

    #
    # Environment
    #

    services: set[str] = field(default_factory=set)
    regions: set[str] = field(default_factory=set)
    accounts: set[str] = field(default_factory=set)
    principals: set[str] = field(default_factory=set)

    #
    # Resource analysis
    #

    resource_analysis: ResourceAnalysis = field(
        default_factory=ResourceAnalysis
    )

    @property
    def has_resources(self) -> bool:
        return self.resource_analysis.resource_count > 0

    @property
    def is_multi_region(self) -> bool:
        return len(self.regions) > 1

    @property
    def is_multi_account(self) -> bool:
        return len(self.accounts) > 1
