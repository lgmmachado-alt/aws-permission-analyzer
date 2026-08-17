from awspa.optimizer.rules.duplicate_statement import DuplicateStatementOptimizer


def test_duplicate_statement():

    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": ["ec2:DescribeInstances"],
                "Resource": "*"
            },
            {
                "Effect": "Allow",
                "Action": ["ec2:DescribeInstances"],
                "Resource": "*"
            }
        ]
    }

    optimizer = DuplicateStatementOptimizer()

    result = optimizer.optimize(policy)

    assert result.changed is True
    assert len(result.policy["Statement"]) == 1
