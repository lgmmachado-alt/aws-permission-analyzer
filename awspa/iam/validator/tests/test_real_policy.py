from awspa.iam.validator.compatibility_validator import (
    CompatibilityValidator,
)

policy = {
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "EC2Management",
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances",
                "ec2:StartInstances",
                "ec2:RunInstances"
            ],
            "Resource": "*"
        }
    ]
}

validator = CompatibilityValidator()

result = validator.validate(policy)

print("=" * 80)
print("AWS Permission Analyzer")
print("=" * 80)
print(f"Valid : {result.valid}")
print(f"Issues: {len(result.issues)}")
print()

for issue in result.issues:
    print(f"[{issue.severity}] {issue.code}")
    print(issue.message)

    if hasattr(issue, "recommendation"):
        print(f"Recommendation: {issue.recommendation}")

    print("-" * 80)
