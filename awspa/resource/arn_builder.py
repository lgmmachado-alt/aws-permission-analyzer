"""
AWS Permission Analyzer

ARN Builder

Centraliza a construção de ARNs dos recursos AWS.
"""

from __future__ import annotations

from .models import ArnParts


class ArnBuilder:
    """
    Builds AWS ARNs from normalized parts.
    """

    # =========================================================

    @staticmethod
    def build(parts: ArnParts) -> str:
        """
        Generic ARN builder.
        """
        return parts.build()

    # =========================================================

    @staticmethod
    def s3_bucket(
        bucket: str,
    ) -> str:

        return f"arn:aws:s3:::{bucket}"

    # =========================================================

    @staticmethod
    def s3_object(
        bucket: str,
        key: str = "*",
    ) -> str:

        return f"arn:aws:s3:::{bucket}/{key}"

    # =========================================================

    @staticmethod
    def kms_key(
        account: str,
        region: str,
        key_id: str,
    ) -> str:

        return (
            f"arn:aws:kms:{region}:{account}:"
            f"key/{key_id}"
        )

    # =========================================================

    @staticmethod
    def ssm_parameter(
        account: str,
        region: str,
        parameter: str,
    ) -> str:

        parameter = parameter.lstrip("/")

        return (
            f"arn:aws:ssm:{region}:{account}:"
            f"parameter/{parameter}"
        )

    # =========================================================

    @staticmethod
    def iam_role(
        account: str,
        role: str,
    ) -> str:

        return (
            f"arn:aws:iam::{account}:"
            f"role/{role}"
        )

    # =========================================================

    @staticmethod
    def iam_user(
        account: str,
        user: str,
    ) -> str:

        return (
            f"arn:aws:iam::{account}:"
            f"user/{user}"
        )

    # =========================================================

    @staticmethod
    def ec2_instance(
        account: str,
        region: str,
        instance: str,
    ) -> str:

        return (
            f"arn:aws:ec2:{region}:{account}:"
            f"instance/{instance}"
        )

    # =========================================================

    @staticmethod
    def ec2_volume(
        account: str,
        region: str,
        volume: str,
    ) -> str:

        return (
            f"arn:aws:ec2:{region}:{account}:"
            f"volume/{volume}"
        )

    # =========================================================

    @staticmethod
    def ec2_snapshot(
        account: str,
        region: str,
        snapshot: str,
    ) -> str:

        return (
            f"arn:aws:ec2:{region}:{account}:"
            f"snapshot/{snapshot}"
        )

    # =========================================================

    @staticmethod
    def ec2_security_group(
        account: str,
        region: str,
        group: str,
    ) -> str:

        return (
            f"arn:aws:ec2:{region}:{account}:"
            f"security-group/{group}"
        )

    # =========================================================

    @staticmethod
    def ec2_subnet(
        account: str,
        region: str,
        subnet: str,
    ) -> str:

        return (
            f"arn:aws:ec2:{region}:{account}:"
            f"subnet/{subnet}"
        )

    # =========================================================

    @staticmethod
    def ec2_vpc(
        account: str,
        region: str,
        vpc: str,
    ) -> str:

        return (
            f"arn:aws:ec2:{region}:{account}:"
            f"vpc/{vpc}"
        )
