"""
DynamoDB ARN builders.
"""

from __future__ import annotations


def table(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds a DynamoDB Table ARN.
    """

    return (
        f"arn:aws:dynamodb:"
        f"{region}:"
        f"{account_id}:"
        f"table/{identifier}"
    )

BUILDERS = {
    "dynamodb.table": table,
}
