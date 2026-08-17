from __future__ import annotations

from awspa.recommendations.builder import RecommendationBuilder
from awspa.recommendations.compiler.models import (
    ResourceEntry,
    StatementGroup,
)


def test_build_single_statement():

    statement = StatementGroup(
        effect="Allow",
        wildcard_only=False,
        actions=[
            "ec2:DescribeImages",
        ],
        resources=[
            ResourceEntry(
                arn="arn:aws:ec2:us-east-1::image/ami-0edcf5aeaab47a40e",
                service="ec2",
                resource_type="image",
                resource_id="ami-0edcf5aeaab47a40e",
            )
        ],
    )

    policy = RecommendationBuilder().build(
        [statement]
    )

    assert policy.version == "2012-10-17"

    assert len(policy.statements) == 1

    recommendation = policy.statements[0]

    assert recommendation.effect == "Allow"

    assert recommendation.actions == [
        "ec2:DescribeImages",
    ]

    assert recommendation.wildcard_only is False

    assert len(recommendation.resources) == 1

    resource = recommendation.resources[0]

    assert (
        resource.arn
        == "arn:aws:ec2:us-east-1::image/ami-0edcf5aeaab47a40e"
    )

    assert resource.service == "ec2"
    assert resource.resource_type == "image"
    assert resource.resource_id == "ami-0edcf5aeaab47a40e"
