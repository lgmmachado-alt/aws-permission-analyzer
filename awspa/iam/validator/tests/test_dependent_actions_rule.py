from awspa.iam.validator.compatibility_validator import (
    CompatibilityValidator,
)

policy = {
    "Statement": [
        {
            "Action": [
                "ec2:RunInstances"
            ],
            "Resource": "*"
        }
    ]
}

validator = CompatibilityValidator()

result = validator.validate(policy)

print("=" * 60)
print("VALID:", result.valid)
print("ISSUES:", len(result.issues))
print("=" * 60)

for issue in result.issues:
    print(f"Code          : {issue.code}")
    print(f"Severity      : {issue.severity}")
    print(f"Message       : {issue.message}")

    if hasattr(issue, "statement"):
        print(f"Statement     : {issue.statement}")

    if hasattr(issue, "action"):
        print(f"Action        : {issue.action}")

    if hasattr(issue, "recommendation"):
        print(f"Recommendation: {issue.recommendation}")

    print("-" * 60)
