from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Resource:
    """
    Represents a single AWS resource.
    """

    service: str

    resource_type: str

    resource_id: str

    arn: str

    def __str__(self) -> str:
        return self.arn
