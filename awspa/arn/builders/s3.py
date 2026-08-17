"""
S3 ARN builders.
"""

from __future__ import annotations


def bucket(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds an S3 Bucket ARN.

    Example:

        arn:aws:s3:::my-bucket
    """

    return f"arn:aws:s3:::{identifier}"


def object(
    *,
    region: str,
    account_id: str,
    identifier: str,
) -> str:
    """
    Builds an S3 Object ARN.

    identifier:

        my-bucket/path/file.txt
    """

    return f"arn:aws:s3:::{identifier}"


BUILDERS = {
    "s3.bucket": bucket,
    "s3.object": object,
}
