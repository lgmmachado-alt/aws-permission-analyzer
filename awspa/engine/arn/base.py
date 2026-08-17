from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from awspa.models import ResourceReference


class ArnResolver(ABC):
    """
    Interface para resolução de ARNs.
    """

    @abstractmethod
    def supports(
        self,
        resource: ResourceReference,
    ) -> bool:
        """
        Retorna True se este resolver
        suporta o recurso informado.
        """

    @abstractmethod
    def resolve(
        self,
        resource: ResourceReference,
    ) -> str:
        """
        Retorna o ARN do recurso.
        """
