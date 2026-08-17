from __future__ import annotations

import gzip

from awspa.cloudtrail.parser import CloudTrailParser


class CloudTrailReader:
    """
    Reads CloudTrail data.

    Supported inputs:

    - gzip bytes (legacy pipeline)
    - JSON payload (new pipeline)
    """

    def __init__(self):

        self._parser = CloudTrailParser()

    # ------------------------------------------------------------------

    def read(self, body):
        """
        Legacy API.

        Receives raw gzip bytes downloaded from S3.
        """

        text = gzip.decompress(body).decode("utf-8")

        yield from self._parser.parse(text)

    # ------------------------------------------------------------------

    def parse(self, payload):
        """
        New API.

        Receives the JSON payload already deserialized by
        CloudTrailDownloader.
        """

        for record in payload.get("Records", []):

            event = self._parser.parse(record)

            if event is not None:
                yield event
