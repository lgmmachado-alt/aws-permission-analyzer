from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

from awspa.parser import CloudTrailParser


class CloudTrailLookupProvider:

    def __init__(self, session):

        self.cloudtrail = session.client("cloudtrail")

    # ---------------------------------------------------------

    def lookup(
        self,
        identity,
        days=30,
    ):

        start = (
            datetime.now(timezone.utc)
            - timedelta(days=days)
        )

        queries = []

        if identity.username:

            queries.append({

                "AttributeKey": "Username",

                "AttributeValue": identity.username,

            })

        for key in identity.access_keys:

            queries.append({

                "AttributeKey": "AccessKeyId",

                "AttributeValue": key,

            })

        seen = set()

        events = []

        paginator = self.cloudtrail.get_paginator(
            "lookup_events"
        )

        for query in queries:

            for page in paginator.paginate(

                LookupAttributes=[query],

                StartTime=start,

            ):

                for item in page.get(
                    "Events",
                    []
                ):

                    event_id = item.get("EventId")

                    if event_id in seen:
                        continue

                    seen.add(event_id)

                    raw = item

                    payload = item.get(
                        "CloudTrailEvent"
                    )

                    if isinstance(
                        payload,
                        str,
                    ):

                        try:

                            raw = json.loads(
                                payload
                            )

                        except Exception:

                            continue

                    try:

                        event = CloudTrailParser.parse(
                            raw
                        )

                    except Exception:

                        continue

                    if event:

                        events.append(event)

        return events
