from dataclasses import dataclass, field

@dataclass(slots=True)
class PolicyDocument:
    version: str = "2012-10-17"
    statements: list["PolicyStatement"] = field(default_factory=list)


@dataclass(slots=True)
class PolicyStatement:
    effect: str
    actions: list[str] = field(default_factory=list)
    resources: list[str] = field(default_factory=list)
    conditions: dict = field(default_factory=dict)
