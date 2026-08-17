from __future__ import annotations

import os

import pytest

from awspa.cloudtrail_lookup import CloudTrailLookup
from awspa.iam_identity_service import IAMIdentityService
from awspa.iam_policy_service import IAMPolicyService
from awspa.iam_session import IAMSession
from awspa.permission_engine import PermissionEngine


PROFILE = os.getenv("AWS_PROFILE")

if not PROFILE:

    pytest.skip(
        "AWS_PROFILE não configurado.",
        allow_module_level=True,
    )


def test_pipeline():

    iam = IAMSession(PROFILE)

    identity = IAMIdentityService(
        iam
    ).get_identity(
        "test-user"
    )

    assert identity is not None

    permissions = IAMPolicyService(
        iam
    ).get_permissions(
        identity.username
    )

    assert len(permissions) > 0

    lookup = CloudTrailLookup(iam)

    events = list(
        lookup.by_identity(
            identity,
            days=7,
        )
    )

    #
    # Não falha caso não existam eventos.
    #
    assert events is not None

    engine = PermissionEngine()

    results = engine.evaluate(
        permissions,
        events,
    )

    assert results is not None
