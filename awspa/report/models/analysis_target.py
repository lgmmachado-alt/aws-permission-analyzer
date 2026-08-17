from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class AnalysisTarget:

    username: str

    profile: str

    account_id: str

    arn: str

    generated_at: datetime

    cloudtrail_events: int

    analysis_window: str = "Last 90 days"

    account_alias: str = ""
