from awspa.output.models import (
    IAMPolicy,
    IAMStatement,
)


def test_create_policy():

    policy = IAMPolicy()

    assert policy.version == "2012-10-17"

    assert policy.statements == []


def test_create_statement():

    statement = IAMStatement(

        effect="Allow"

    )

    assert statement.effect == "Allow"

    assert statement.actions == []

    assert statement.resources == []
