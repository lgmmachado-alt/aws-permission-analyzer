from __future__ import annotations

from awspa.cloudtrail.event import CloudTrailEvent
from awspa.identity import Identity
from awspa.identity_type import IdentityType


class IdentityResolver:
    """
    Resolve uma identidade normalizada a partir de um evento CloudTrail.
    """

    @classmethod
    def resolve(cls, event: CloudTrailEvent) -> Identity:

        resolver = cls()

        #
        # IAM User
        #
        identity = resolver._resolve_iam_user(event)
        if identity:
            return identity

        #
        # AssumeRole / STS
        #
        identity = resolver._resolve_assumed_role(event)
        if identity:
            return identity

        #
        # AWS SSO
        #
        identity = resolver._resolve_sso(event)
        if identity:
            return identity

        #
        # Root
        #
        identity = resolver._resolve_root(event)
        if identity:
            return identity

        #
        # Lambda
        #
        identity = resolver._resolve_lambda(event)
        if identity:
            return identity

        #
        # EC2 Instance Profile
        #
        identity = resolver._resolve_instance_profile(event)
        if identity:
            return identity

        #
        # Unknown
        #
        return resolver._resolve_unknown(event)

    # ------------------------------------------------------------------

    def _resolve_iam_user(
        self,
        event: CloudTrailEvent,
    ) -> Identity | None:

        if event.identity_type != "IAMUser":
            return None

        return Identity(
            identity_type=IdentityType.IAM_USER,
            username=event.username,
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
            access_keys=[event.access_key] if event.access_key else [],
            source_ip=event.source_ip,
            user_agent=event.user_agent,
        )

    # ------------------------------------------------------------------

    def _resolve_assumed_role(
        self,
        event: CloudTrailEvent,
    ) -> Identity | None:

        if event.identity_type != "AssumedRole":
            return None

        session_name = None

        #
        # arn:aws:sts::ACCOUNT:assumed-role/Admin/Luciano
        #
        if event.user_arn and ":assumed-role/" in event.user_arn:
            parts = event.user_arn.split("/")
            if len(parts) >= 3:
                session_name = parts[-1]

        #
        # AROAXXXXX:Luciano
        #
        elif event.principal_id and ":" in event.principal_id:
            session_name = event.principal_id.split(":")[-1]

        return Identity(
            identity_type=IdentityType.ASSUMED_ROLE,
            username=session_name,
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
            session_name=session_name,
            session_issuer_arn=event.session_issuer_arn,
            session_issuer_name=event.session_issuer_name,
            source_ip=event.source_ip,
            user_agent=event.user_agent,
        )

    # ------------------------------------------------------------------

    def _resolve_sso(
        self,
        event: CloudTrailEvent,
    ) -> Identity | None:

        if not event.session_issuer_name:
            return None

        if "AWSReservedSSO" not in event.session_issuer_name:
            return None

        return Identity(
            identity_type=IdentityType.AWS_SSO,
            username=event.username,
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
            session_name=event.session_name,
            session_issuer_arn=event.session_issuer_arn,
            session_issuer_name=event.session_issuer_name,
            source_ip=event.source_ip,
            user_agent=event.user_agent,
        )

    # ------------------------------------------------------------------

    def _resolve_root(
        self,
        event: CloudTrailEvent,
    ) -> Identity | None:

        if event.identity_type != "Root":
            return None

        return Identity(
            identity_type=IdentityType.ROOT,
            username="root",
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
        )

    # ------------------------------------------------------------------

    def _resolve_lambda(
        self,
        event: CloudTrailEvent,
    ) -> Identity | None:

        if not event.user_arn:
            return None

        if ":assumed-role/" not in event.user_arn:
            return None

        if "lambda" not in event.user_arn.lower():
            return None

        return Identity(
            identity_type=IdentityType.LAMBDA,
            username=event.session_name,
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
        )

    # ------------------------------------------------------------------

    def _resolve_instance_profile(
        self,
        event: CloudTrailEvent,
    ) -> Identity | None:

        if not event.user_arn:
            return None

        if ":assumed-role/" not in event.user_arn:
            return None

        if "i-" not in event.user_arn.lower():
            return None

        return Identity(
            identity_type=IdentityType.INSTANCE_PROFILE,
            username=event.session_name,
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
        )

    # ------------------------------------------------------------------

    def _resolve_unknown(
        self,
        event: CloudTrailEvent,
    ) -> Identity:

        return Identity(
            identity_type=IdentityType.UNKNOWN,
            username=event.username,
            arn=event.user_arn,
            principal_id=event.principal_id,
            account_id=event.account_id,
            source_ip=event.source_ip,
            user_agent=event.user_agent,
        )
