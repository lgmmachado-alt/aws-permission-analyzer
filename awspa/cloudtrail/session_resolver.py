from __future__ import annotations

from awspa.models import CloudTrailEvent
from awspa.iam_identity import IAMIdentity


class CloudTrailSessionResolver:
    """
    Aprende dinamicamente todas as identidades utilizadas
    pela sessão (IAM User -> AssumeRole -> Role -> ...)
    """

    def __init__(self, identity: IAMIdentity):

        self.identity = identity

        self.arns = set()

        self.principals = set()

        self.access_keys = set(identity.access_keys)

        if identity.arn:
            self.arns.add(identity.arn.lower())

        if identity.user_id:
            self.principals.add(identity.user_id)

    # ---------------------------------------------------------

    def process(
        self,
        event: CloudTrailEvent,
    ):

        raw = event.raw

        #
        # Apenas AssumeRole
        #
        if event.permission != "sts:AssumeRole":
            return

        response = raw.get(
            "responseElements",
            {}
        )

        assumed = response.get(
            "assumedRoleUser",
            {}
        )

        arn = assumed.get("arn")

        if arn:
            self.arns.add(
                arn.lower()
            )

        principal = assumed.get(
            "assumedRoleId"
        )

        if principal:
            self.principals.add(
                principal
            )

        credentials = response.get(
            "credentials",
            {}
        )

        access_key = credentials.get(
            "accessKeyId"
        )

        if access_key:
            self.access_keys.add(
                access_key
            )

    # ---------------------------------------------------------

    def matches(
        self,
        event: CloudTrailEvent,
    ) -> bool:

        if (
            event.arn
            and event.arn.lower() in self.arns
        ):
            return True

        if (
            event.principal_id
            and any(
                p in event.principal_id
                for p in self.principals
            )
        ):
            return True

        if (
            event.access_key
            and event.access_key in self.access_keys
        ):
            return True

        if (
            event.username
            and self.identity.username
            and event.username.lower()
            == self.identity.username.lower()
        ):
            return True

        return False
