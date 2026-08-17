from awspa.optimizer.rules.statement_merge import (
    StatementMergeOptimizer,
)


def test_statement_merge():

    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "ec2:DescribeInstances"
                ],
                "Resource": "*"
            },
            {
                "Effect": "Allow",
                "Action": [
                    "ec2:DescribeImages"
                ],
                "Resource": "*"
            }
        ]
    }

    optimizer = StatementMergeOptimizer()

    result = optimizer.optimize(policy)

    assert result.changed is True
    assert len(result.policy["Statement"]) == 1

    actions = result.policy["Statement"][0]["Action"]

    assert sorted(actions) == [
        "ec2:DescribeImages",
        "ec2:DescribeInstances"
    ]
