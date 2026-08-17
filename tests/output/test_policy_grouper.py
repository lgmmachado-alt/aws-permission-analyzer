from awspa.output.models import IAMPolicy
from awspa.output.policy_grouper import PolicyGrouper

from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationStatement,
    RecommendationResource,
)


def test_group_empty_policy():

    recommendation = RecommendationPolicy()

    policy = PolicyGrouper().group(
        recommendation
    )

    assert isinstance(
        policy,
        IAMPolicy,
    )

    assert len(policy.statements) == 0


def test_group_single_statement():

    recommendation = RecommendationPolicy()

    statement = RecommendationStatement(

        effect="Allow",

        action="ec2:DescribeImages",

    )

    statement.resources.append(

        RecommendationResource(

            service="ec2",

            resource_type="image",

            resource_id="ami-123456",

            arn="arn:aws:ec2:us-east-1::image/ami-123456",

        )

    )

    recommendation.statements.append(
        statement
    )

    policy = PolicyGrouper().group(
        recommendation
    )

    assert len(policy.statements) == 1

    stmt = policy.statements[0]

    assert stmt.effect == "Allow"

    assert stmt.actions == [
        "ec2:DescribeImages"
    ]

    assert stmt.resources == [
        "arn:aws:ec2:us-east-1::image/ami-123456"
    ]
