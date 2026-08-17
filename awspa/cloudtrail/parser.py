from __future__ import annotations

import json
from collections.abc import Iterator
from datetime import datetime

from awspa.cloudtrail.event import CloudTrailEvent


class CloudTrailParser:
    """
    Converte registros do CloudTrail em objetos CloudTrailEvent.

    Compatível com:

        CloudTrailParser.parse(record)

    e

        list(CloudTrailParser().parse(json_document))
    """

    @staticmethod
    def _parse_datetime(timestamp: str | None) -> datetime | None:
        if not timestamp:
            return None

        try:
            return datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            )
        except Exception:
            return None

    @staticmethod
    def parse_record(
        record: dict,
    ) -> CloudTrailEvent:

        identity = record.get(
            "userIdentity",
            {},
        )

        session_context = identity.get(
            "sessionContext",
            {},
        )

        session_issuer = session_context.get(
            "sessionIssuer",
            {},
        )

        return CloudTrailEvent(

            #
            # Event
            #
            event_id=record.get(
                "eventID",
                "",
            ),

            event_time=CloudTrailParser._parse_datetime(
                record.get("eventTime")
            ),

            event_source=record.get(
                "eventSource",
                "",
            ),

            event_name=record.get(
                "eventName",
                "",
            ),

            aws_region=record.get(
                "awsRegion",
                "",
            ),

            account_id=identity.get(
                "accountId",
                "",
            ),

            #
            # Identity
            #
            identity_type=identity.get(
                "type",
            ),

            username=identity.get(
                "userName",
            ),

            user_arn=identity.get(
                "arn",
            ),

            principal_id=identity.get(
                "principalId",
            ),

            access_key=identity.get(
                "accessKeyId",
            ),

            #
            # STS / AssumeRole
            #
            session_issuer_arn=session_issuer.get(
                "arn",
            ),

            session_issuer_name=session_issuer.get(
                "userName",
            ),

            session_name=session_context.get(
                "sessionName",
            ),

            #
            # Request metadata
            #
            source_ip=record.get(
                "sourceIPAddress",
            ),

            user_agent=record.get(
                "userAgent",
            ),

            event_category=record.get(
                "eventCategory",
            ),

            management_event=record.get(
                "managementEvent",
                True,
            ),

            read_only=record.get(
                "readOnly",
                False,
            ),

            #
            # Payload
            #
            request_parameters=record.get(
                "requestParameters",
                {},
            ),

            response_elements=record.get(
                "responseElements",
                {},
            ),

            resources=record.get(
                "resources",
                [],
            ),

            raw_event=record,
        )

    def parse(
        self,
        data: dict | str,
    ) -> CloudTrailEvent | Iterator[CloudTrailEvent]:
        """
        Compatibilidade com V2 e V3.

        dict -> CloudTrailEvent

        str -> Iterator[CloudTrailEvent]
        """

        if isinstance(
            data,
            dict,
        ):
            return self.parse_record(data)

        if isinstance(
            data,
            str,
        ):

            document = json.loads(data)

            return (
                self.parse_record(record)
                for record in document.get(
                    "Records",
                    [],
                )
            )

        raise TypeError(
            f"Unsupported type: {type(data).__name__}"
        )
