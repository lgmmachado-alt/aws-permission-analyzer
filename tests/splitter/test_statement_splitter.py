from awspa.recommendations.models import (
    RecommendationResource,
    RecommendationStatement,
)
from awspa.splitter.statement_splitter import (
    StatementSplitter,
)


def _resource(index: int) -> RecommendationResource:
    return RecommendationResource(
        service="iam",
        resource_type="role",
        resource_id=f"role-{index}",
        arn=f"arn:aws:iam::123456789012:role/role-{index}",
    )


def test_small_statement_is_preserved():

    statement = RecommendationStatement(
        effect="Allow",
        actions=["iam:GetRole"],
        resources=[_resource(1)],
    )

    splitter = StatementSplitter()

    result = splitter.split(statement)

    assert len(result) == 1
    assert result[0] is statement


def test_oversized_statement_is_split():

    statement = RecommendationStatement(
        effect="Allow",
        actions=[
            "iam:GetRole",
            "iam:ListRolePolicies",
        ],
        resources=[
            _resource(index)
            for index in range(200)
        ],
    )

    splitter = StatementSplitter()

    result = splitter.split(statement)

    assert len(result) > 1

    assert sum(
        len(item.resources)
        for item in result
    ) == 200


def test_split_preserves_actions():

    actions = [
        "iam:GetRole",
        "iam:ListRolePolicies",
    ]

    statement = RecommendationStatement(
        effect="Allow",
        actions=actions,
        resources=[
            _resource(index)
            for index in range(200)
        ],
    )

    result = StatementSplitter().split(
        statement
    )

    for item in result:
        assert item.actions == actions


def test_split_preserves_effect():

    statement = RecommendationStatement(
        effect="Deny",
        actions=["iam:GetRole"],
        resources=[
            _resource(index)
            for index in range(200)
        ],
    )

    result = StatementSplitter().split(
        statement
    )

    for item in result:
        assert item.effect == "Deny"


def test_wildcard_statement_cannot_be_split():

    statement = RecommendationStatement(
        effect="Allow",
        actions=[
            "iam:GetRole",
        ] * 1000,
        wildcard_only=True,
    )

    splitter = StatementSplitter()

    try:
        splitter.split(statement)
    except ValueError as exc:
        assert "wildcard" in str(exc).lower()
        return

    raise AssertionError(
        "Expected ValueError"
    )
