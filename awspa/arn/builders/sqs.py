"""
SQS ARN builders.
"""

from __future__ import annotations


def queue(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds an SQS Queue ARN.
    """

    return (
        f"arn:aws:sqs:"
        f"{region}:"
        f"{account_id}:"
        f"{identifier}"
    )

BUILDERS = {
    "sqs.queue": queue,
}
