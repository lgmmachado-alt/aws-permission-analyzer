from awspa.output.iam_validator import (
    IAMPolicyValidator,
)


def test_valid_policy():

    validator = IAMPolicyValidator()

    policy = {

        "Version": "2012-10-17",

        "Statement": [

            {

                "Effect": "Allow",

                "Action": "ec2:DescribeImages",

                "Resource": [

                    "*"

                ],

            }

        ],

    }

    errors = validator.validate(
        policy
    )

    assert errors == []


def test_invalid_version():

    validator = IAMPolicyValidator()

    policy = {

        "Version": "2025-01-01",

        "Statement": [],

    }

    errors = validator.validate(
        policy
    )

    assert len(errors) > 0
