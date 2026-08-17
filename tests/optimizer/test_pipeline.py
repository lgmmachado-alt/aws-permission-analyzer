from awspa.optimizer.registry import build_pipeline


def test_pipeline():

    policy = {
        "Version": "2012-10-17",
        "Statement": [

            {
                "Effect": "Allow",
                "Action": [
                    "ec2:*",
                    "ec2:DescribeInstances"
                ],
                "Resource": "*"
            },

            {
                "Effect": "Allow",
                "Action": [
                    "ec2:*",
                    "ec2:DescribeInstances"
                ],
                "Resource": "*"
            }
        ]
    }

    pipeline = build_pipeline()

    result = pipeline.optimize(policy)

    assert result.changed is True

    assert len(result.policy["Statement"]) == 1

    actions = result.policy["Statement"][0]["Action"]

    assert actions == [
        "ec2:*"
    ]
