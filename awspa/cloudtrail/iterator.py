from collections.abc import Iterator

from awspa.cloudtrail.reader import CloudTrailReader
from awspa.cloudtrail.session import CloudTrailSession


class CloudTrailIterator:
    """
    Streams CloudTrail events from S3.
    """

    def __init__(
        self,
        session: CloudTrailSession,
        bucket: str,
    ):

        self._bucket = bucket
        self._reader = CloudTrailReader()
        self._client = session.s3_client()

    def iterate(
        self,
        keys: list[str],
    ) -> Iterator:

        for key in keys:

            response = self._client.get_object(
                Bucket=self._bucket,
                Key=key,
            )

            body = response["Body"].read()

            yield from self._reader.read(body)
