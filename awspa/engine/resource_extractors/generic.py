from __future__ import annotations

from awspa.models import CloudTrailEvent
from awspa.models import ResourceReference

from .base import ResourceExtractor


class GenericResourceExtractor(ResourceExtractor):
    """
    Extractor genérico.

    Utilizado como fallback quando nenhum extractor específico
    consegue identificar os recursos de um evento CloudTrail.
    """

    def supports(
        self,
        event: CloudTrailEvent,
    ) -> bool:
        """
        O extractor genérico suporta qualquer evento.
        """
        return True

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:
        """
        Retorna uma lista vazia.

        O Least Privilege Generator decidirá posteriormente
        utilizar Resource="*" quando nenhum recurso específico
        puder ser identificado.
        """
        return []
