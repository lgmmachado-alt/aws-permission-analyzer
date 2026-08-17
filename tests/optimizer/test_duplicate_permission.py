from awspa.optimizer.rules.duplicate_permission import (
    DuplicatePermissionOptimizer,
)


def test_duplicate_permission():

    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "ec2:*",
                    "ec2:DescribeInstances",
                    "ec2:DescribeImages"
                ],
                "Resource": "*"
            }
        ]
    }

    optimizer = DuplicatePermissionOptimizer()

    result = optimizer.optimize(policy)

    assert result.changed is True

    actions = result.policy["Statement"][0]["Action"]

    assert actions == ["ec2:*"]
