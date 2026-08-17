from dataclasses import dataclass, field

from awspa.core.statement import Statement


@dataclass(slots=True)
class Policy:
    """
    Represents an IAM Policy.
    """

    version: str = "2012-10-17"

    statements: list[Statement] = field(default_factory=list)
