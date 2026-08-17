"""
Lambda ARN builders.
"""

from __future__ import annotations


def function(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds a Lambda Function ARN.

    Example
    -------
    arn:aws:lambda:sa-east-1:123456789012:function:my-function
    """

    return (
        f"arn:aws:lambda:"
        f"{region}:"
        f"{account_id}:"
        f"function:{identifier}"
    )

BUILDERS = {
    "lambda.function": function,
}
