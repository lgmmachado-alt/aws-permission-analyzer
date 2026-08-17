from awspa.output.policy_grouper import PolicyGrouper

from awspa.recommendations.models import (
    RecommendationPolicy,
    RecommendationStatement,
    RecommendationResource,
)


def create_statement(action: str):

    statement = RecommendationStatement(

        effect="Allow",

        action=action,

    )

    statement.resources.append(

        RecommendationResource(

            service="ec2",

            resource_type="image",

            resource_id="*",

            arn="*",

        )

    )

    return statement


def test_group_same_resource():

    recommendation = RecommendationPolicy()

    recommendation.statements.append(

        create_statement(
            "ec2:DescribeImages"
        )

    )

    recommendation.statements.append(

        create_statement(
            "ec2:DescribeAddresses"
        )

    )

    recommendation.statements.append(

        create_statement(
            "ec2:DescribeInstances"
        )

    )

    policy = PolicyGrouper().group(
        recommendation
    )

    #
    # Deve existir apenas um Statement
    #
    assert len(policy.statements) == 1

    statement = policy.statements[0]

    #
    # Deve conter três Actions
    #
    assert len(statement.actions) == 3

    assert statement.actions == [

        "ec2:DescribeAddresses",

        "ec2:DescribeImages",

        "ec2:DescribeInstances",

    ]

    #
    # Apenas um Resource
    #
    assert statement.resources == ["*"]
