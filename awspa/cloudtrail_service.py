import json


class CloudTrailService:

    def __init__(self, session):

        self.cloudtrail = session.client("cloudtrail")

    # ---------------------------------------------------------

    def _permission(self, event):

        event_name = event.get("EventName", "")
        source = event.get("EventSource", "")

        if source.endswith(".amazonaws.com"):
            service = source[:-14]
        else:
            service = source

        return service, event_name, f"{service}:{event_name}"

    # ---------------------------------------------------------

    def lookup_identity(self, identity):

        events = []
        seen = set()

        queries = []

        #
        # Username
        #
        if getattr(identity, "username", None):

            queries.append({

                "AttributeKey": "Username",

                "AttributeValue": identity.username

            })

        #
        # Access Keys
        #
        for access_key in getattr(identity, "access_keys", []):

            queries.append({

                "AttributeKey": "AccessKeyId",

                "AttributeValue": access_key

            })

        for query in queries:

            paginator = self.cloudtrail.get_paginator(
                "lookup_events"
            )

            for page in paginator.paginate(
                LookupAttributes=[query]
            ):

                for event in page.get("Events", []):

                    service, action, permission = self._permission(event)

                    #
                    # Evita duplicados
                    #
                    uid = (
                        event.get("EventId"),
                        permission
                    )

                    if uid in seen:
                        continue

                    seen.add(uid)

                    raw = event

                    #
                    # Sempre tenta expandir o CloudTrailEvent
                    #
                    if isinstance(
                        event.get("CloudTrailEvent"),
                        str
                    ):

                        try:

                            raw = json.loads(
                                event["CloudTrailEvent"]
                            )

                        except Exception:

                            raw = event

                    events.append({

                        "permission": permission,

                        "service": service,

                        "action": action,

                        "event_name": action,

                        "event_time": event.get("EventTime"),

                        "username": query["AttributeValue"],

                        "source": event.get("EventSource"),

                        "raw": raw

                    })

        return events
