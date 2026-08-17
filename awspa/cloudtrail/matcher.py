from __future__ import annotations

from awspa.cloudtrail.event import CloudTrailEvent
from awspa.identity import Identity
from awspa.identity_resolver import IdentityResolver


class CloudTrailMatcher:
    """
    Compara uma identidade AWS com um evento CloudTrail.

    O CloudTrailMatcher não interpreta mais o CloudTrail.
    Toda a inteligência fica concentrada no IdentityResolver.
    """

    @classmethod
    def matches(
        cls,
        event: CloudTrailEvent,
        identity: Identity,
    ) -> bool:

        resolved = IdentityResolver.resolve(event)

        return cls._matches_identity(
            resolved,
            identity,
        )

    # ------------------------------------------------------------------

    @staticmethod
    def _matches_identity(
        event_identity: Identity,
        target_identity: Identity,
    ) -> bool:

        #
        # 1 - Access Key (mais confiável)
        #
        if (
            event_identity.access_keys
            and target_identity.access_keys
        ):

            if any(
                key in target_identity.access_keys
                for key in event_identity.access_keys
            ):
                return True

        #
        # 2 - ARN
        #
        if (
            event_identity.arn
            and target_identity.arn
            and event_identity.arn.lower()
            == target_identity.arn.lower()
        ):
            return True

        #
        # 3 - PrincipalId
        #
        if (
            event_identity.principal_id
            and target_identity.principal_id
            and event_identity.principal_id
            == target_identity.principal_id
        ):
            return True

        #
        # 4 - Username
        #
        if (
            event_identity.username
            and target_identity.username
            and event_identity.username.lower()
            == target_identity.username.lower()
        ):
            return True

        #
        # 5 - Session Name
        #
        if (
            event_identity.session_name
            and target_identity.session_name
            and event_identity.session_name.lower()
            == target_identity.session_name.lower()
        ):
            return True

        #
        # 6 - Username contido no ARN
        #
        if (
            event_identity.arn
            and target_identity.username
            and target_identity.username.lower()
            in event_identity.arn.lower()
        ):
            return True

        return False
