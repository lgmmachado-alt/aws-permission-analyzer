from types import SimpleNamespace

from awspa.rules.engine import RuleEngine


def test_wildcard_rule():

    metadata = SimpleNamespace(

        service="sts",

        action="GetCallerIdentity",

        wildcard_only=True,

    )

    statement = {

        "Resource": [

            "arn:aws:sts:::caller"

        ]

    }

    errors = RuleEngine().validate(

        metadata,

        statement,

    )

    assert len(errors) == 1


def test_valid_wildcard():

    metadata = SimpleNamespace(

        service="sts",

        action="GetCallerIdentity",

        wildcard_only=True,

    )

    statement = {

        "Resource": [

            "*"

        ]

    }

    errors = RuleEngine().validate(

        metadata,

        statement,

    )

    assert errors == []
