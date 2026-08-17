"""
SSM ARN builders.
"""

from __future__ import annotations


def parameter(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    if identifier.startswith("arn:"):
        return identifier

    return (
        f"arn:aws:ssm:"
        f"{region}:"
        f"{account_id}:"
        f"parameter/{identifier}"
    )


def document(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    if identifier.startswith("arn:"):
        return identifier

    return (
        f"arn:aws:ssm:"
        f"{region}:"
        f"{account_id}:"
        f"document/{identifier}"
    )


def managed_instance(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    if identifier.startswith("arn:"):
        return identifier

    return (
        f"arn:aws:ssm:"
        f"{region}:"
        f"{account_id}:"
        f"managed-instance/{identifier}"
    )


BUILDERS = {
    "ssm.parameter": parameter,
    "ssm.document": document,
    "ssm.managed-instance": managed_instance,
}
