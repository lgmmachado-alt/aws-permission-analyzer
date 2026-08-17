from awspa.packer.policy_packer import PolicyPacker
from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationResource,
    RecommendationStatement,
)


def _statement(
    index: int,
    resources: int,
) -> RecommendationStatement:

    statement = RecommendationStatement(
        effect="Allow",
    )

    statement.actions.append(
        f"iam:TestAction{index}"
    )

    for resource in range(resources):

        statement.resources.append(
            RecommendationResource(
                service="iam",
                resource_type="role",
                resource_id=f"Role{index}_{resource}",
                arn=(
                    "arn:aws:iam::123456789012:"
                    f"role/TestRole{index}_{resource}"
                ),
            )
        )

    return statement


def test_policy_packer_preserves_statements():

    policy = RecommendationPolicy()

    #
    # Gera uma policy relativamente grande
    #
    for index in range(25):

        policy.statements.append(
            _statement(
                index=index,
                resources=30,
            )
        )

    packer = PolicyPacker()

    result = packer.pack(
        identity="test-user",
        account_id="123456789012",
        policy=policy,
    )

    #
    # Deve existir pelo menos uma policy
    #
    assert result.count >= 1

    #
    # Todas devem respeitar o limite AWS
    #
    for packed in result.policies:

        assert packed.size <= 10240

    #
    # Nenhum statement pode desaparecer
    #
    original = len(policy.statements)

    generated = sum(
        len(
            packed.policy.statements
        )
        for packed in result.policies
    )

    assert generated == original

    #
    # Nenhuma policy pode ficar vazia
    #
    for packed in result.policies:

        assert packed.statement_count > 0
