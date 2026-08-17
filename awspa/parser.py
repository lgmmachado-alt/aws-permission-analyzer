"""
AWS Permission Analyzer

CloudTrail Parser

Converte um registro bruto do CloudTrail em um objeto CloudTrailEvent.
"""

from datetime import datetime, timezone

from awspa.models import CloudTrailEvent


class CloudTrailParser:
    """
    Converte registros do CloudTrail em objetos CloudTrailEvent.
    """

    @staticmethod
    def _parse_datetime(value: str) -> datetime:

        if not value:
            return datetime.now(timezone.utc)

        return datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

    @staticmethod
    def parse_record(record: dict) -> CloudTrailEvent | None:
        """
        Compatibilidade com a API mais recente.

        Os testes utilizam:

            CloudTrailParser.parse_record(record)

        enquanto o código legado utiliza:

            CloudTrailParser.parse(record)
        """

        return CloudTrailParser.parse(record)

    @staticmethod
    def parse(record: dict) -> CloudTrailEvent | None:
        """
        Converte um registro bruto do CloudTrail.

        IMPORTANTE:
        Eventos com AccessDenied, UnauthorizedOperation,
        Client.UnauthorizedOperation ou SCP Deny NÃO são
        descartados, pois representam tentativas reais de
        utilização de permissões e devem ser considerados
        pelo Permission Analyzer.
        """

        if not record:
            return None

        user = record.get(
            "userIdentity",
            {}
        )

        session = user.get(
            "sessionContext",
            {}
        )

        issuer = session.get(
            "sessionIssuer",
            {}
        )

        service = (
            record.get(
                "eventSource",
                ""
            )
            .replace(
                ".amazonaws.com",
                ""
            )
        )

        action = record.get(
            "eventName",
            ""
        )

        permission = f"{service}:{action}"

        username = (
            user.get("userName")
            or issuer.get("userName")
            or ""
        )

        arn = (
            user.get("arn")
            or issuer.get("arn")
            or ""
        )

        principal_id = user.get(
            "principalId",
            ""
        )

        access_key = user.get(
            "accessKeyId",
            ""
        )

        return CloudTrailEvent(

            account=record.get(
                "recipientAccountId",
                ""
            ),

            event_time=CloudTrailParser._parse_datetime(
                record.get("eventTime")
            ),

            service=service,

            action=action,

            permission=permission,

            username=username,

            arn=arn,

            principal_id=principal_id,

            access_key=access_key,

            source_ip=record.get(
                "sourceIPAddress",
                ""
            ),

            user_agent=record.get(
                "userAgent",
                ""
            ),

            event_type=record.get(
                "eventType",
                ""
            ),

            aws_region=record.get(
                "awsRegion",
                ""
            ),

            raw=record,

        )
