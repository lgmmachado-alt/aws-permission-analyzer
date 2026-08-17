"""
IAM ARN builders.
"""

from __future__ import annotations


def role(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    return f"arn:aws:iam::{account_id}:role/{identifier}"


def user(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    return f"arn:aws:iam::{account_id}:user/{identifier}"


def group(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    return f"arn:aws:iam::{account_id}:group/{identifier}"


def policy(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    return f"arn:aws:iam::{account_id}:policy/{identifier}"


def instance_profile(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    return (
        f"arn:aws:iam::{account_id}:"
        f"instance-profile/{identifier}"
    )


BUILDERS = {
    "iam.role": role,
    "iam.user": user,
    "iam.group": group,
    "iam.policy": policy,
    "iam.instance-profile": instance_profile,
}
