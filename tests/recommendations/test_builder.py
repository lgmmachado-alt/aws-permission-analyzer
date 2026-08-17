from __future__ import annotations

from types import SimpleNamespace

from awspa.models import ResourceReference
from awspa.recommendations.builder import RecommendationBuilder


def test_build_single_statement():

    permission = SimpleNamespace(

        effect="Allow",

        action="ec2:DescribeImages",

        resources=[

            ResourceReference(

                arn="arn:aws:ec2:us-east-1::image/ami-0edcf5aeaab47a40e",

                service="ec2",

                resource_type="image",

                resource_id="ami-0edcf5aeaab47a40e",

                account="123456789012",

                region="us-east-1",

            )

        ],

    )

    policy = RecommendationBuilder().build(
        [permission]
    )

    assert len(policy.statements) == 1

    statement = policy.statements[0]

    assert statement.effect == "Allow"

    assert statement.action == "ec2:DescribeImages"

    assert len(statement.resources) == 1

    resource = statement.resources[0]

    assert (
        resource.arn
        ==
        "arn:aws:ec2:us-east-1::image/ami-0edcf5aeaab47a40e"
    )
