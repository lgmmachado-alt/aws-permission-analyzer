from awspa.iam.services.catalog import ActionCatalog

catalog = ActionCatalog()

metadata = catalog.get("ec2:DescribeInstances")

print(metadata)
print(metadata.supports_resource)

from awspa.iam.validator.compatibility_validator import (
    CompatibilityValidator,
)

policy = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "ec2:DescribeInstances",
            "Resource": (
                "arn:aws:ec2:sa-east-1:"
                "123456789012:instance/i-123456"
            ),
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
