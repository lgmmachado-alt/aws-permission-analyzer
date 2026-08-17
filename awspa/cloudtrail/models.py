from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class CloudTrailObject:

    bucket: str

    key: str

    region: str

    size: int

    last_modified: datetime
