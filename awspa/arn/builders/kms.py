"""
KMS ARN builders.
"""

from __future__ import annotations


def key(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds a KMS Key ARN.
    """

    if identifier.startswith("arn:"):
        return identifier

    return (
        f"arn:aws:kms:"
        f"{region}:"
        f"{account_id}:"
        f"key/{identifier}"
    )


BUILDERS = {
    "kms.key": key,
}
