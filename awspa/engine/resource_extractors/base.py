from __future__ import annotations

from abc import ABC, abstractmethod

from awspa.models import CloudTrailEvent
from awspa.models import ResourceReference


class ResourceExtractor(ABC):
    """
    Contrato para extratores de recursos AWS.

    Cada implementação é responsável por identificar
    recursos de um serviço específico (IAM, EC2, S3, etc.)
    a partir de um CloudTrailEvent.
    """

    @abstractmethod
    def supports(
        self,
        event: CloudTrailEvent,
    ) -> bool:
        """
        Retorna True se este extractor consegue
        processar o evento informado.
        """
        raise NotImplementedError

    @abstractmethod
    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:
        """
        Extrai os recursos utilizados pelo evento.

        Retorna uma lista vazia caso nenhum recurso
        possa ser identificado.
        """
        raise NotImplementedError
