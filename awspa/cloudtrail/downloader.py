from __future__ import annotations

import gzip
import json
from io import BytesIO

from awspa.cloudtrail.models import CloudTrailObject


class CloudTrailDownloader:

    def __init__(self, session):

        self.session = session
        self.s3 = session.s3

    # ---------------------------------------------------------

    def download(
        self,
        obj: CloudTrailObject,
    ):

        buffer = BytesIO()

        self.s3.download_fileobj(
            Bucket=obj.bucket,
            Key=obj.key,
            Fileobj=buffer,
        )

        buffer.seek(0)

        with gzip.GzipFile(fileobj=buffer, mode="rb") as gz:

            return json.load(gz)

    # ---------------------------------------------------------

    def records(
        self,
        obj: CloudTrailObject,
    ):

        payload = self.download(obj)

        return payload.get(
            "Records",
            []
        )

    # ---------------------------------------------------------

    def iter_records(
        self,
        obj: CloudTrailObject,
    ):

        yield from self.records(obj)
