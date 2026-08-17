"""
AWS Permission Analyzer

Resource Bootstrap

Registers all resource extractors.
"""
from awspa.resource.extractors.ec2.image import ImageExtractor
from awspa.resource.registry import ExtractorRegistry

#
# EC2
#
from awspa.resource.extractors.ec2.instance import InstanceExtractor
from awspa.resource.extractors.ec2.subnet import SubnetExtractor
from awspa.resource.extractors.ec2.security_group import SecurityGroupExtractor
from awspa.resource.extractors.ec2.associate_address import (
    AssociateAddressExtractor,
)

#
# IAM
#
from awspa.resource.extractors.iam.role import IAMRoleExtractor

#
# KMS
#
from awspa.resource.extractors.kms.key import KMSKeyExtractor

#
# S3
#
from awspa.resource.extractors.s3.object import S3ObjectExtractor


def create_registry() -> ExtractorRegistry:
    """
    Creates and populates the extractor registry.
    """

    registry = ExtractorRegistry()

    #
    # EC2
    #
    registry.register(InstanceExtractor())
    registry.register(
        ImageExtractor()
    )
    registry.register(SubnetExtractor())
    registry.register(SecurityGroupExtractor())
    registry.register(AssociateAddressExtractor())

    #
    # IAM
    #
    registry.register(IAMRoleExtractor())

    #
    # KMS
    #
    registry.register(KMSKeyExtractor())

    #
    # S3
    #
    registry.register(S3ObjectExtractor())

    return registry
