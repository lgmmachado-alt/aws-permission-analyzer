"""
CloudWatch Logs ARN builders.
"""

from __future__ import annotations


def log_group(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds a CloudWatch Log Group ARN.

    Example:
    arn:aws:logs:sa-east-1:123456789012:log-group:/aws/lambda/my-function
    """

    return (
        f"arn:aws:logs:"
        f"{region}:"
        f"{account_id}:"
        f"log-group:{identifier}"
    )

BUILDERS = {
    "logs.log-group": log_group,
}
