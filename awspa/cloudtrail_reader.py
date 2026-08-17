from __future__ import annotations

from datetime import datetime, timedelta, timezone
from io import BytesIO
import gzip
import json

from awspa.iam_identity import IAMIdentity
from awspa.parser import CloudTrailParser


class CloudTrailReader:

    def __init__(self, aws):

        self.aws = aws
        self.s3 = aws.s3
        self.bucket = aws.bucket

        self.base_prefix = self._detect_base_prefix()

        print(f"CloudTrail prefix: {self.base_prefix}")

    # ------------------------------------------------------------

    def _detect_base_prefix(self) -> str:

        paginator = self.s3.get_paginator(
            "list_objects_v2"
        )

        for page in paginator.paginate(
            Bucket=self.bucket,
            Delimiter="/",
        ):

            for prefix in page.get(
                "CommonPrefixes",
                [],
            ):

                root = prefix["Prefix"]

                resp = self.s3.list_objects_v2(
                    Bucket=self.bucket,
                    Prefix=root + "AWSLogs/",
                    MaxKeys=1,
                )

                if resp.get("KeyCount", 0):

                    return root + "AWSLogs/"

        raise RuntimeError(
            "AWSLogs não encontrado."
        )

    # ------------------------------------------------------------

    def _regions(self, account):

        paginator = self.s3.get_paginator(
            "list_objects_v2"
        )

        prefix = (
            f"{self.base_prefix}"
            f"{self.aws.organization}/"
            f"{account}/"
            "CloudTrail/"
        )

        for page in paginator.paginate(
            Bucket=self.bucket,
            Prefix=prefix,
            Delimiter="/",
        ):

            for item in page.get(
                "CommonPrefixes",
                [],
            ):

                yield item["Prefix"]

    # ------------------------------------------------------------
    def list_files(self, account, days=30):

        paginator = self.s3.get_paginator(
            "list_objects_v2"
        )

        limit = (
            datetime.now(timezone.utc)
            - timedelta(days=days)
        )

        total = 0

        for region_prefix in self._regions(account):

            print(region_prefix)

            for page in paginator.paginate(
                Bucket=self.bucket,
                Prefix=region_prefix,
                PaginationConfig={
                    "PageSize": 1000
                },
            ):

                contents = page.get(
                    "Contents",
                    []
                )

                if not contents:
                    continue

                for obj in contents:

                    key = obj["Key"]

                    if not key.endswith(".json.gz"):
                        continue

                    if "CloudTrail-Digest" in key:
                        continue

                    if obj["LastModified"] < limit:
                        continue

                    total += 1

                    yield key

        print()
        print(
            f"CloudTrail files: {total}"
        )

    # ------------------------------------------------------------
    def _matches_identity(
        self,
        record,
        identity: IAMIdentity,
    ):

        user = record.get(
            "userIdentity",
            {}
        )

        if user.get("userName") == identity.username:
            return True

        if user.get("arn") == identity.arn:
            return True

        access_key = user.get("accessKeyId")

        if (
            access_key
            and access_key in identity.access_keys
        ):
            return True

        principal = user.get(
            "principalId",
            ""
        )

        if (
            identity.user_id
            and identity.user_id in principal
        ):
            return True

        issuer = (
            user.get(
                "sessionContext",
                {}
            )
            .get(
                "sessionIssuer",
                {}
            )
        )

        if issuer.get("arn") == identity.arn:
            return True

        if issuer.get("userName") == identity.username:
            return True

        return False

    # ------------------------------------------------------------

    def read(
        self,
        account,
        identity,
        days=30,
    ):

        files = 0
        records = 0
        matched = 0
        valid = 0

        for key in self.list_files(
            account,
            days,
        ):

            files += 1

            try:

                buffer = BytesIO()

                self.s3.download_fileobj(
                    Bucket=self.bucket,
                    Key=key,
                    Fileobj=buffer,
                )

                buffer.seek(0)

                with gzip.GzipFile(
                    fileobj=buffer
                ) as gz:

                    payload = json.load(gz)

                for record in payload.get(
                    "Records",
                    []
                ):

                    records += 1

                    if not self._matches_identity(
                        record,
                        identity,
                    ):
                        continue

                    matched += 1

                    event = CloudTrailParser.parse(
                        record
                    )

                    if event is None:
                        continue

                    valid += 1

                    yield event

            except Exception as ex:

                print(
                    f"ERROR: {key}"
                )
                print(ex)

        print()
        print("=" * 70)
        print(f"Files processed : {files}")
        print(f"Records read    : {records}")
        print(f"Matched records : {matched}")
        print(f"Valid events    : {valid}")
        print("=" * 70)
