from __future__ import annotations

from abc import abstractmethod

from awspa.engine.resource_extractors.base import (
    ResourceExtractor,
)
from awspa.models import (
    CloudTrailEvent,
    ResourceReference,
)


class EC2BaseExtractor(ResourceExtractor):
    """
    Classe base para todos os extractors EC2.

    Centraliza a lógica comum para identificar se um evento
    pertence ao serviço EC2 e construir os ResourceReference
    a partir dos IDs retornados por extract_ids().
    """

    EVENT_NAME: str = ""

    RESOURCE_TYPE: str = ""

    FIELD: str = ""

    # ---------------------------------------------------------

    def supports(
        self,
        event: CloudTrailEvent,
    ) -> bool:

        service = event.event_source.split(".", 1)[0]

        return (
            service == "ec2"
            and event.event_name == self.EVENT_NAME
        )

    # ---------------------------------------------------------

    def extract(
        self,
        event: CloudTrailEvent,
    ) -> list[ResourceReference]:

        resources: list[ResourceReference] = []

        for resource_id in self.extract_ids(event):

            if not resource_id:
                continue

            resources.append(

                ResourceReference(

                    arn="",

                    service="ec2",

                    resource_type=self.RESOURCE_TYPE,

                    resource_id=resource_id,

                    account=event.account_id,

                    region=event.aws_region or "",

                )

            )

        return resources

    # ---------------------------------------------------------

    @abstractmethod
    def extract_ids(
        self,
        event: CloudTrailEvent,
    ) -> list[str]:
        """
        Retorna os IDs dos recursos encontrados no evento.
        """
        raise NotImplementedError
