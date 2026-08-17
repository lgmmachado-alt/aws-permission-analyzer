from __future__ import annotations

from dataclasses import dataclass, field

from awspa.iam.models.resource_type_metadata import (
    ResourceTypeMetadata,
)


@dataclass(slots=True, frozen=True)
class ActionMetadata:
    """
    Descreve uma Action do IAM.

    Exemplo:
        ec2:DescribeInstances
        s3:GetObject
        kms:Decrypt
    """

    action: str
    service: str

    access_level: str

    supports_resource: bool = False

    resource_types: list[ResourceTypeMetadata] = field(
        default_factory=list
    )

    supports_conditions: bool = False

    condition_keys: list[str] = field(default_factory=list)

    dependent_actions: list[str] = field(default_factory=list)

    description: str = ""

    def resource_required(self) -> bool:
        """
        Retorna True quando a action suporta
        Resource específico.
        """
        return self.supports_resource

    def wildcard_only(self) -> bool:
        """
        True quando a action deve utilizar
        Resource="*".
        """
        return not self.supports_resource

    def has_conditions(self) -> bool:
        """
        Indica se a action suporta Condition.
        """
        return self.supports_conditions

    @property
    def name(self) -> str:
        return self.action

    @property
    def resource_count(self) -> int:
        return len(self.resource_types)

    @property
    def condition_count(self) -> int:
        return len(self.condition_keys)
