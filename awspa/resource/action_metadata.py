"""
AWS Permission Analyzer

Action Metadata

Catálogo de metadados das Actions IAM.
"""

from __future__ import annotations

from .models import ActionMetadata


# ======================================================================
# ACTION METADATA
# ======================================================================

ACTION_METADATA: dict[str, ActionMetadata] = {

    #
    # ------------------------------------------------------------------
    # Amazon S3
    # ------------------------------------------------------------------
    #

    "s3:GetObject": ActionMetadata(
        action="s3:GetObject",
        service="s3",
        extractor="s3",
        resource_type="object",
    ),

    "s3:PutObject": ActionMetadata(
        action="s3:PutObject",
        service="s3",
        extractor="s3",
        resource_type="object",
    ),

    "s3:DeleteObject": ActionMetadata(
        action="s3:DeleteObject",
        service="s3",
        extractor="s3",
        resource_type="object",
    ),

    "s3:ListBucket": ActionMetadata(
        action="s3:ListBucket",
        service="s3",
        extractor="s3",
        resource_type="bucket",
    ),

    #
    # ------------------------------------------------------------------
    # AWS KMS
    # ------------------------------------------------------------------
    #

    "kms:Decrypt": ActionMetadata(
        action="kms:Decrypt",
        service="kms",
        extractor="kms",
        resource_type="key",
    ),

    "kms:Encrypt": ActionMetadata(
        action="kms:Encrypt",
        service="kms",
        extractor="kms",
        resource_type="key",
    ),

    "kms:GenerateDataKey": ActionMetadata(
        action="kms:GenerateDataKey",
        service="kms",
        extractor="kms",
        resource_type="key",
    ),

    "kms:GetKeyPolicy": ActionMetadata(
        action="kms:GetKeyPolicy",
        service="kms",
        extractor="kms",
        resource_type="key",
    ),

    #
    # ------------------------------------------------------------------
    # AWS SSM
    # ------------------------------------------------------------------
    #

    "ssm:GetParameter": ActionMetadata(
        action="ssm:GetParameter",
        service="ssm",
        extractor="ssm",
        resource_type="parameter",
    ),

    "ssm:GetParameters": ActionMetadata(
        action="ssm:GetParameters",
        service="ssm",
        extractor="ssm",
        resource_type="parameter",
    ),

    "ssm:PutParameter": ActionMetadata(
        action="ssm:PutParameter",
        service="ssm",
        extractor="ssm",
        resource_type="parameter",
    ),

    #
    # ------------------------------------------------------------------
    # IAM
    # ------------------------------------------------------------------
    #

    "iam:PassRole": ActionMetadata(
        action="iam:PassRole",
        service="iam",
        extractor="iam",
        resource_type="role",
    ),

    "iam:GetRole": ActionMetadata(
        action="iam:GetRole",
        service="iam",
        extractor="iam",
        resource_type="role",
    ),

    "iam:GetUser": ActionMetadata(
        action="iam:GetUser",
        service="iam",
        extractor="iam",
        resource_type="user",
    ),

    #
    # ------------------------------------------------------------------
    # EC2
    # ------------------------------------------------------------------
    #

    "ec2:RunInstances": ActionMetadata(
        action="ec2:RunInstances",
        service="ec2",
        extractor="ec2",
        resource_type="instance",
    ),

    "ec2:StartInstances": ActionMetadata(
        action="ec2:StartInstances",
        service="ec2",
        extractor="ec2",
        resource_type="instance",
    ),

    "ec2:StopInstances": ActionMetadata(
        action="ec2:StopInstances",
        service="ec2",
        extractor="ec2",
        resource_type="instance",
    ),

    #
    # ------------------------------------------------------------------
    # Read-only actions
    # ------------------------------------------------------------------
    #

    "ec2:Describe*": ActionMetadata(
        action="ec2:Describe*",
        service="ec2",
        extractor="ec2",
        resource_supported=False,
        wildcard_only=True,
        description="AWS requires Resource='*'.",
    ),

    "iam:List*": ActionMetadata(
        action="iam:List*",
        service="iam",
        extractor="iam",
        resource_supported=False,
        wildcard_only=True,
        description="AWS requires Resource='*'.",
    ),

    "iam:Get*": ActionMetadata(
        action="iam:Get*",
        service="iam",
        extractor="iam",
        resource_supported=False,
        wildcard_only=True,
        description="AWS requires Resource='*'.",
    ),

    "kms:List*": ActionMetadata(
        action="kms:List*",
        service="kms",
        extractor="kms",
        resource_supported=False,
        wildcard_only=True,
        description="AWS requires Resource='*'.",
    ),

    "logs:Describe*": ActionMetadata(
        action="logs:Describe*",
        service="logs",
        extractor="logs",
        resource_supported=False,
        wildcard_only=True,
        description="AWS requires Resource='*'.",
    ),
}


# ======================================================================
# Helpers
# ======================================================================

def get(action: str) -> ActionMetadata | None:
    """
    Returns metadata for one IAM Action.

    Supports wildcard entries such as:
        ec2:Describe*
        iam:Get*
        kms:List*
    """

    metadata = ACTION_METADATA.get(action)

    if metadata:
        return metadata

    service, _, operation = action.partition(":")

    if not operation:
        return None

    prefixes = (
        "Describe",
        "List",
        "Get",
    )

    for prefix in prefixes:
        if operation.startswith(prefix):
            return ACTION_METADATA.get(f"{service}:{prefix}*")

    return None


# ======================================================================

def supports_resource(action: str) -> bool:
    """
    Returns True if the action supports resource-level permissions.

    Unknown actions are assumed to support resources until the
    metadata catalog explicitly defines otherwise.
    """

    metadata = get(action)

    if metadata is None:
        return True

    return metadata.resource_supported


# ======================================================================

def extractor(action: str) -> str | None:
    """
    Returns the extractor responsible for an action.
    """

    metadata = get(action)

    if metadata is None:
        return None

    return metadata.extractor
