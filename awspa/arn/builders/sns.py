"""
SNS ARN builders.
"""

from __future__ import annotations


def topic(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds an SNS Topic ARN.
    """

    return (
        f"arn:aws:sns:"
        f"{region}:"
        f"{account_id}:"
        f"{identifier}"
    )

BUILDERS = {
    "sns.topic": topic,
}
