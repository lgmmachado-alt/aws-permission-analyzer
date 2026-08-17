from awspa.iam.validator.compatibility_validator import (
    CompatibilityValidator,
)


policy = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances",
                "ec2:InvalidAction",
            ],
            "Resource": [],
        }
    ],
}

validator = CompatibilityValidator()

result = validator.validate(policy)

print("=" * 60)

print("VALID:", result.valid)

print()

for issue in result.issues:
    print(issue)

print("=" * 60)
