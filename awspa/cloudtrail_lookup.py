from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

from awspa.identity_resolver import IdentityResolver
from awspa.parser import CloudTrailParser
from awspa.iam_identity import IAMIdentity


class CloudTrailLookup:

    def __init__(self, session):

        self.client = session.client("cloudtrail")
        self.resolver = IdentityResolver()

    def _lookup(self, **kwargs):

        paginator = self.client.get_paginator("lookup_events")

        for page in paginator.paginate(**kwargs):

            for event in page.get("Events", []):

                raw = event.get("CloudTrailEvent")

                if not raw:
                    continue

                try:
                    parsed = CloudTrailParser.parse(
                        json.loads(raw)
                    )
                except Exception:
                    continue

                if parsed is None:
                    continue

                yield parsed

    def by_identity(
        self,
        identity: IAMIdentity,
        days: int = 30,
    ):

        start = datetime.now(timezone.utc) - timedelta(days=days)
        end = datetime.now(timezone.utc)

        yielded = set()

        #
        # Primeiro tenta Username
        #
        if identity.username:

            for parsed in self._lookup(

                LookupAttributes=[{
                    "AttributeKey": "Username",
                    "AttributeValue": identity.username
                }],

                StartTime=start,
                EndTime=end

            ):

                key = (
                    parsed.event_time,
                    parsed.permission,
                    parsed.principal_id,
                )

                if key in yielded:
                    continue

                yielded.add(key)

                yield parsed

        #
        # Depois Access Keys
        #
        for access_key in identity.access_keys:

            for parsed in self._lookup(

                LookupAttributes=[{
                    "AttributeKey": "AccessKeyId",
                    "AttributeValue": access_key
                }],

                StartTime=start,
                EndTime=end

            ):

                key = (
                    parsed.event_time,
                    parsed.permission,
                    parsed.principal_id,
                )

                if key in yielded:
                    continue

                yielded.add(key)

                yield parsed
