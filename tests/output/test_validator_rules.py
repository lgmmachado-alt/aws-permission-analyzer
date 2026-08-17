from awspa.output.iam_validator import IAMPolicyValidator


def test_validator_detects_invalid_wildcard():

    validator = IAMPolicyValidator()

    policy = {

        "Version": "2012-10-17",

        "Statement": [

            {

                "Effect": "Allow",

                "Action": "sts:GetCallerIdentity",

                "Resource": [

                    "arn:aws:sts:::caller"

                ],

            }

        ],

    }

    errors = validator.validate(policy)

    assert len(errors) > 0
