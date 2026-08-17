"""
AWS Permission Analyzer

Regras de identificação de recursos EC2.
"""

from __future__ import annotations

EC2_RULES: dict[str, dict[str, str]] = {

    # ======================================================
    # Instances
    # ======================================================

    "RunInstances": {
        "instanceId": "instance",
        "imageId": "image",
        "subnetId": "subnet",
        "securityGroupId": "security-group",
        "networkInterfaceId": "network-interface",
        "launchTemplateId": "launch-template",
    },

    "TerminateInstances": {
        "instanceId": "instance",
    },

    "StartInstances": {
        "instanceId": "instance",
    },

    "StopInstances": {
        "instanceId": "instance",
    },

    "RebootInstances": {
        "instanceId": "instance",
    },

    "DescribeInstances": {
        "instanceId": "instance",
    },

    # ======================================================
    # VPC
    # ======================================================

    "CreateVpc": {
        "vpcId": "vpc",
    },

    "DeleteVpc": {
        "vpcId": "vpc",
    },

    "DescribeVpcs": {
        "vpcId": "vpc",
    },

    # ======================================================
    # Subnet
    # ======================================================

    "CreateSubnet": {
        "subnetId": "subnet",
        "vpcId": "vpc",
    },

    "DeleteSubnet": {
        "subnetId": "subnet",
    },

    "DescribeSubnets": {
        "subnetId": "subnet",
    },

    # ======================================================
    # Security Groups
    # ======================================================

    "CreateSecurityGroup": {
        "securityGroupId": "security-group",
        "vpcId": "vpc",
    },

    "DeleteSecurityGroup": {
        "securityGroupId": "security-group",
    },

    "AuthorizeSecurityGroupIngress": {
        "securityGroupId": "security-group",
    },

    "AuthorizeSecurityGroupEgress": {
        "securityGroupId": "security-group",
    },

    "RevokeSecurityGroupIngress": {
        "securityGroupId": "security-group",
    },

    "RevokeSecurityGroupEgress": {
        "securityGroupId": "security-group",
    },

    "DescribeSecurityGroups": {
        "securityGroupId": "security-group",
    },

    # ======================================================
    # Volumes
    # ======================================================

    "CreateVolume": {
        "volumeId": "volume",
    },

    "DeleteVolume": {
        "volumeId": "volume",
    },

    "AttachVolume": {
        "volumeId": "volume",
        "instanceId": "instance",
    },

    "DetachVolume": {
        "volumeId": "volume",
        "instanceId": "instance",
    },

    "DescribeVolumes": {
        "volumeId": "volume",
    },

    # ======================================================
    # Snapshots
    # ======================================================

    "CreateSnapshot": {
        "snapshotId": "snapshot",
        "volumeId": "volume",
    },

    "DeleteSnapshot": {
        "snapshotId": "snapshot",
    },

    "DescribeSnapshots": {
        "snapshotId": "snapshot",
    },

    # ======================================================
    # Elastic IP
    # ======================================================

    "AllocateAddress": {
        "allocationId": "elastic-ip",
    },

    "AssociateAddress": {
        "allocationId": "elastic-ip",
        "instanceId": "instance",
        "networkInterfaceId": "network-interface",
    },

    "DisassociateAddress": {
        "allocationId": "elastic-ip",
    },

    "ReleaseAddress": {
        "allocationId": "elastic-ip",
    },

    # ======================================================
    # Network Interfaces
    # ======================================================

    "CreateNetworkInterface": {
        "networkInterfaceId": "network-interface",
        "subnetId": "subnet",
    },

    "DeleteNetworkInterface": {
        "networkInterfaceId": "network-interface",
    },
}
