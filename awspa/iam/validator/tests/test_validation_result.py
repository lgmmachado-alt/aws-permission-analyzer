from awspa.iam.validator.validation_issue import ValidationIssue
from awspa.iam.validator.validation_result import ValidationResult


def main() -> None:
    result = ValidationResult()

    result.add(
        ValidationIssue(
            code="EMPTY_RESOURCE",
            message="Resource cannot be empty.",
            severity="ERROR",
        )
    )

    result.add(
        ValidationIssue(
            code="MISSING_CONDITION",
            message="Condition recommended.",
            severity="WARNING",
        )
    )

    print("=" * 60)
    print("Validation Result Test")
    print("=" * 60)
    print("Valid:", result.valid)
    print("Errors:", result.error_count)
    print("Warnings:", result.warning_count)
    print("Infos:", result.info_count)
    print("Issues:", result.issue_count)
    print("=" * 60)


if __name__ == "__main__":
    main()
