"""
AWS Permission Analyzer

KMS Action Metadata
"""

from __future__ import annotations

from awspa.resource.models import ActionMetadata


KMS_ACTIONS: dict[str, ActionMetadata] = {

    #
    # Read
    #

    "kms:DescribeKey": ActionMetadata(
        action="kms:DescribeKey",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Read",
    ),

    "kms:GetKeyPolicy": ActionMetadata(
        action="kms:GetKeyPolicy",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Read",
    ),

    "kms:GetKeyRotationStatus": ActionMetadata(
        action="kms:GetKeyRotationStatus",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Read",
    ),

    "kms:GetPublicKey": ActionMetadata(
        action="kms:GetPublicKey",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Read",
    ),

    "kms:Decrypt": ActionMetadata(
        action="kms:Decrypt",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Read",
    ),

    #
    # Write
    #

    "kms:Encrypt": ActionMetadata(
        action="kms:Encrypt",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Write",
    ),

    "kms:GenerateDataKey": ActionMetadata(
        action="kms:GenerateDataKey",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Write",
    ),

    "kms:GenerateDataKeyWithoutPlaintext": ActionMetadata(
        action="kms:GenerateDataKeyWithoutPlaintext",
        service="kms",
        extractor="kms",
        resource_type="key",
        access_level="Write",
    ),

    #
    # List
    #

    "kms:ListAliases": ActionMetadata(
        action="kms:ListAliases",
        service="kms",
        extractor="kms",
        resource_supported=False,
        wildcard_only=True,
        access_level="List",
        description="AWS requires Resource='*'.",
    ),

    "kms:ListKeys": ActionMetadata(
        action="kms:ListKeys",
        service="kms",
        extractor="kms",
        resource_supported=False,
        wildcard_only=True,
        access_level="List",
        description="AWS requires Resource='*'.",
    ),

    "kms:List*": ActionMetadata(
        action="kms:List*",
        service="kms",
        extractor="kms",
        resource_supported=False,
        wildcard_only=True,
        access_level="List",
        description="AWS requires Resource='*'.",
    ),
}
