from __future__ import annotations

from dataclasses import dataclass, field

from awspa.identity_type import IdentityType


@dataclass(slots=True)
class Identity:
    """
    Identidade normalizada utilizada pelo Permission Analyzer.

    Pode representar um IAM User, AssumeRole, AWS SSO,
    Lambda, EC2 Instance Profile, OIDC, etc.
    """

    #
    # Tipo
    #
    identity_type: IdentityType = IdentityType.UNKNOWN

    #
    # Identificação principal
    #
    username: str | None = None

    arn: str | None = None

    principal_id: str | None = None

    account_id: str | None = None

    #
    # IAM
    #
    access_keys: list[str] = field(default_factory=list)

    #
    # STS / AssumeRole
    #
    session_name: str | None = None

    session_issuer_arn: str | None = None

    session_issuer_name: str | None = None

    #
    # Informações adicionais
    #
    source_ip: str | None = None

    user_agent: str | None = None

    # ------------------------------------------------------------------

    @property
    def is_iam_user(self) -> bool:
        return self.identity_type is IdentityType.IAM_USER

    @property
    def is_assumed_role(self) -> bool:
        return self.identity_type is IdentityType.ASSUMED_ROLE

    @property
    def is_sso(self) -> bool:
        return self.identity_type is IdentityType.AWS_SSO

    @property
    def is_oidc(self) -> bool:
        return self.identity_type is IdentityType.OIDC

    @property
    def is_lambda(self) -> bool:
        return self.identity_type is IdentityType.LAMBDA

    @property
    def is_instance_profile(self) -> bool:
        return self.identity_type is IdentityType.INSTANCE_PROFILE

    @property
    def display_name(self) -> str:

        if self.username:
            return self.username

        if self.session_name:
            return self.session_name

        if self.arn:
            return self.arn

        return "Unknown"
