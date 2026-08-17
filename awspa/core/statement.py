from dataclasses import dataclass, field


@dataclass(slots=True)
class Statement:
    """
    Represents one IAM Statement.
    """

    effect: str = "Allow"

    actions: list[str] = field(default_factory=list)

    resources: list[str] = field(default_factory=list)

    conditions: dict = field(default_factory=dict)
