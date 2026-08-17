from awspa.output.iam_serializer import IAMSerializer
from awspa.output.policy_grouper import PolicyGrouper

from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationResource,
    RecommendationStatement,
)


def test_serialize_single_statement():

    recommendation = RecommendationPolicy()

    statement = RecommendationStatement(

        effect="Allow",

        action="ec2:DescribeImages",

    )

    statement.resources.append(

        RecommendationResource(

            service="ec2",

            resource_type="image",

            resource_id="ami-0edcf5aeaab47a40e",

            arn="arn:aws:ec2:us-east-1::image/ami-0edcf5aeaab47a40e",

        )

    )

    recommendation.statements.append(
        statement
    )

    #
    # Recommendation -> IAMPolicy
    #
    policy = PolicyGrouper().group(
        recommendation
    )

    #
    # IAMPolicy -> JSON
    #
    result = IAMSerializer().serialize(
        policy
    )

    assert result["Version"] == "2012-10-17"

    assert len(result["Statement"]) == 1

    stmt = result["Statement"][0]

    assert stmt["Effect"] == "Allow"

    assert stmt["Action"] == "ec2:DescribeImages"

    assert stmt["Resource"].startswith(
        "arn:aws:ec2:"
    )
