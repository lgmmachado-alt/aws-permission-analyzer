from collections.abc import Iterator

from botocore.client import BaseClient


class ScannerPaginator:

    def __init__(
        self,
        client: BaseClient,
    ):

        self._client = client

    def paginate(
        self,
        bucket: str,
    ) -> Iterator[dict]:

        paginator = self._client.get_paginator(
            "list_objects_v2"
        )

        for page in paginator.paginate(
            Bucket=bucket,
        ):

            yield from page.get(
                "Contents",
                [],
            )
