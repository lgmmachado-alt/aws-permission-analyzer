from __future__ import annotations

from enum import StrEnum


class IdentityType(StrEnum):

    IAM_USER = "IAMUser"

    ASSUMED_ROLE = "AssumedRole"

    AWS_SSO = "AWSSSO"

    OIDC = "OIDC"

    INSTANCE_PROFILE = "InstanceProfile"

    LAMBDA = "Lambda"

    ROOT = "Root"

    UNKNOWN = "Unknown"
