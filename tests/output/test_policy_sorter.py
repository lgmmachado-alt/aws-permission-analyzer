from awspa.output.models import (
    IAMPolicy,
    IAMStatement,
)

from awspa.output.policy_sorter import (
    PolicySorter,
)


def test_sort_actions():

    policy = IAMPolicy()

    statement = IAMStatement(

        effect="Allow",

    )

    statement.actions.extend(

        [

            "ec2:DescribeInstances",

            "ec2:DescribeAddresses",

            "ec2:DescribeImages",

        ]

    )

    statement.resources.append("*")

    policy.statements.append(statement)

    PolicySorter().sort(policy)

    assert statement.actions == [

        "ec2:DescribeAddresses",

        "ec2:DescribeImages",

        "ec2:DescribeInstances",

    ]
