from awspa.packer.policy_packer import (
    PolicyPacker,
)
from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationResource,
    RecommendationStatement,
)


def _resource(index: int) -> RecommendationResource:
    return RecommendationResource(
        service="iam",
        resource_type="role",
        resource_id=f"role-{index}",
        arn=(
            "arn:aws:iam::123456789012:"
            f"role/very-long-role-name-{index}"
        ),
    )


def test_policy_packer_splits_large_statement():

    statement = RecommendationStatement(
        effect="Allow",
        actions=[
            "iam:GetRole",
            "iam:ListAttachedRolePolicies",
            "iam:ListRolePolicies",
        ],
        resources=[
            _resource(index)
            for index in range(300)
        ],
    )

    policy = RecommendationPolicy(
        statements=[statement],
    )

    packer = PolicyPacker()

    result = packer.pack(
        identity="test-user",
        account_id="123456789012",
        policy=policy,
    )

    assert result.count >= 1

    assert result.total_statements > 1

    for packed in result.policies:
        assert packed.size <= 6016


def test_policy_packer_preserves_all_resources():

    resources = [
        _resource(index)
        for index in range(300)
    ]

    statement = RecommendationStatement(
        effect="Allow",
        actions=["iam:GetRole"],
        resources=resources,
    )

    policy = RecommendationPolicy(
        statements=[statement],
    )

    result = PolicyPacker().pack(
        identity="test-user",
        account_id="123456789012",
        policy=policy,
    )

    packed_resources = []

    for packed in result.policies:
        for item in packed.policy.statements:
            packed_resources.extend(
                resource.arn
                for resource in item.resources
            )

    assert len(packed_resources) == 300

    assert set(packed_resources) == {
        resource.arn
        for resource in resources
    }
