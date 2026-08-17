from __future__ import annotations

from collections.abc import Iterable

from awspa.models import CloudTrailEvent


class CloudTrailResourceHelper:
    """
    Utilitários para leitura de eventos CloudTrail.

    Centraliza o acesso aos principais blocos do evento e
    disponibiliza funções auxiliares para localizar valores
    em estruturas JSON arbitrárias.
    """

    @staticmethod
    def get_resources(
        event: CloudTrailEvent,
    ) -> list[dict]:

        return event.raw_event.get(
            "resources",
            [],
        )

    @staticmethod
    def get_request(
        event: CloudTrailEvent,
    ) -> dict:

        return event.raw_event.get(
            "requestParameters",
            {},
        )

    @staticmethod
    def get_response(
        event: CloudTrailEvent,
    ) -> dict:

        return event.raw_event.get(
            "responseElements",
            {},
        )

    @staticmethod
    def get_user_identity(
        event: CloudTrailEvent,
    ) -> dict:

        return event.raw_event.get(
            "userIdentity",
            {},
        )

    @staticmethod
    def get_session_context(
        event: CloudTrailEvent,
    ) -> dict:

        return (
            CloudTrailResourceHelper
            .get_user_identity(event)
            .get("sessionContext", {})
        )

    @staticmethod
    def get_session_issuer(
        event: CloudTrailEvent,
    ) -> dict:

        return (
            CloudTrailResourceHelper
            .get_session_context(event)
            .get("sessionIssuer", {})
        )

    @staticmethod
    def get_region(
        event: CloudTrailEvent,
    ) -> str:

        return event.aws_region or ""

    @staticmethod
    def get_account(
        event: CloudTrailEvent,
    ) -> str:

        return event.account_id or ""

    @staticmethod
    def get_event_name(
        event: CloudTrailEvent,
    ) -> str:

        return event.event_name

    @staticmethod
    def get_service(
        event: CloudTrailEvent,
    ) -> str:

        return event.event_source.split(".", 1)[0]

    # ==========================================================
    # Generic helpers
    # ==========================================================

    @staticmethod
    def get_string(
        data: dict,
        key: str,
        default: str = "",
    ) -> str:

        value = data.get(key)

        return value if isinstance(value, str) else default

    @staticmethod
    def get_dict(
        data: dict,
        key: str,
    ) -> dict:

        value = data.get(key)

        return value if isinstance(value, dict) else {}

    @staticmethod
    def get_list(
        data: dict,
        key: str,
    ) -> list:

        value = data.get(key)

        return value if isinstance(value, list) else []

    # ==========================================================
    # Recursive search
    # ==========================================================

    @classmethod
    def find_values(
        cls,
        data,
        key: str,
    ) -> list:

        values: list = []

        cls._walk(
            data,
            key,
            values,
        )

        return values

    @classmethod
    def _walk(
        cls,
        value,
        target: str,
        results: list,
    ) -> None:

        if isinstance(value, dict):

            for k, v in value.items():

                if k == target:
                    results.append(v)

                cls._walk(
                    v,
                    target,
                    results,
                )

        elif isinstance(value, Iterable) and not isinstance(
            value,
            (str, bytes),
        ):

            for item in value:

                cls._walk(
                    item,
                    target,
                    results,
                )
