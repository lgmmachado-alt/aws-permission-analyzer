from __future__ import annotations

from datetime import datetime, timedelta, timezone

from awspa.cloudtrail.models import CloudTrailObject

from time import perf_counter
from awspa.scanner_metrics import ScannerMetrics

class CloudTrailScanner:

    def __init__(self, session):

        self.session = session

        self.s3 = session.s3
        self.bucket = session.bucket
        self.organization = session.organization
        self.base_prefix = session.base_prefix

    # ------------------------------------------------------------------

    def list_regions(self, account):

        prefix = (
            f"{self.base_prefix}"
            f"{self.organization}/"
            f"{account}/"
            "CloudTrail/"
        )

        response = self.s3.list_objects_v2(
            Bucket=self.bucket,
            Prefix=prefix,
            Delimiter="/",
        )

        for item in response.get("CommonPrefixes", []):

            yield item["Prefix"]

    # ------------------------------------------------------------------

    def _daily_prefix(self, region_prefix, day):

        return (
            f"{region_prefix}"
            f"{day.year:04d}/"
            f"{day.month:02d}/"
            f"{day.day:02d}/"
        )

    # ------------------------------------------------------------------

    def list_objects(
        self,
        account,
        days=30,
    ):

        today = datetime.now(timezone.utc)

        total_files = 0
        total_calls = 0

        metrics = ScannerMetrics()

        for region_prefix in self.list_regions(account):

            region = region_prefix.rstrip("/").split("/")[-1]

            print()
            print(f"Region: {region}")

            for offset in range(days):

                day = today - timedelta(days=offset)

                prefix = self._daily_prefix(
                    region_prefix,
                    day,
                )

                continuation = None

                while True:

                    request = {
                        "Bucket": self.bucket,
                        "Prefix": prefix,
                        "MaxKeys": 1000,
                    }

                    if continuation:
                        request["ContinuationToken"] = continuation

                    response = self.s3.list_objects_v2(
                        **request
                    )

                    total_calls += 1

                    contents = response.get(
                        "Contents",
                        []
                    )

                    if contents:

                        print(
                            f"{day:%Y-%m-%d} -> "
                            f"{len(contents)} arquivos"
                        )

                    for obj in contents:

                        key = obj["Key"]

                        if not key.endswith(".json.gz"):
                            continue

                        if "CloudTrail-Digest" in key:
                            continue

                        total_files += 1

                        yield CloudTrailObject(
                            bucket=self.bucket,
                            key=key,
                            region=region,
                            size=obj["Size"],
                            last_modified=obj["LastModified"],
                        )

                    if not response.get(
                        "IsTruncated",
                        False,
                    ):
                        break

                    continuation = response[
                        "NextContinuationToken"
                    ]

        print()
        print("=" * 70)
        print("SCANNER")
        print("=" * 70)
        print(f"S3 Calls : {total_calls}")
        print(f"Files    : {total_files}")
        print("=" * 70)
