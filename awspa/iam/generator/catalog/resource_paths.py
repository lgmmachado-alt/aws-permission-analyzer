"""
CloudTrail resource extraction metadata.

Maps:

(service, action, resource_type)

↓

CloudTrail JSON paths
"""

from __future__ import annotations


COMMON_PATHS: dict[str, list[str]] = {

    #
    # IAM
    #

    "role": [
        "requestParameters.roleName",
    ],

    "user": [
        "requestParameters.userName",
    ],

    "group": [
        "requestParameters.groupName",
    ],

    "policy": [
        "requestParameters.policyArn",
    ],

    "instance-profile": [
        "requestParameters.instanceProfileName",
    ],

    #
    # Lambda
    #

    "function": [
        "requestParameters.functionName",
    ],

    #
    # DynamoDB
    #

    "table": [
        "requestParameters.tableName",
    ],

    #
    # S3
    #

    "bucket": [
        "requestParameters.bucketName",
    ],

    "object": [
        "requestParameters.key",
    ],

    #
    # SNS
    #

    "topic": [
        "requestParameters.topicArn",
    ],

    #
    # SQS
    #

    "queue": [
        "requestParameters.queueUrl",
    ],
}


RESOURCE_PATHS: dict[
    tuple[str, str, str],
    list[str],
] = {

    #
    # EC2
    #

    (
        "ec2",
        "RunInstances",
        "instance",
    ): [
        "responseElements.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "StartInstances",
        "instance",
    ): [
        "requestParameters.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "StopInstances",
        "instance",
    ): [
        "requestParameters.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "TerminateInstances",
        "instance",
    ): [
        "requestParameters.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "RebootInstances",
        "instance",
    ): [
        "requestParameters.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "CreateVolume",
        "volume",
    ): [
        "responseElements.volumeId",
    ],

    (
        "ec2",
        "DeleteVolume",
        "volume",
    ): [
        "requestParameters.volumeId",
    ],

    (
        "ec2",
        "CreateSnapshot",
        "snapshot",
    ): [
        "responseElements.snapshotId",
    ],

    (
        "ec2",
        "DeleteSnapshot",
        "snapshot",
    ): [
        "requestParameters.snapshotId",
    ],

    #
    # EC2 - Read / Describe
    #

    (
        "ec2",
        "DescribeImages",
        "image",
    ): [
        "requestParameters.imagesSet.items[].imageId",
    ],

    (
        "ec2",
        "DescribeInstanceStatus",
        "instance",
    ): [
        "requestParameters.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "DescribeAddresses",
        "elastic-ip",
    ): [
        "requestParameters.filterSet.items[].valueSet.items[].value",
    ],
        (
        "ec2",
        "DescribeInstances",
        "instance",
    ): [
        "requestParameters.instancesSet.items[].instanceId",
    ],

    (
        "ec2",
        "DescribeVolumes",
        "volume",
    ): [
        "requestParameters.volumeSet.items[].volumeId",
    ],
}


#
# Resource types observed in CloudTrail even when the
# AWS IAM Service Authorization Reference does not
# declare them as resource-level permissions.
#
OBSERVED_RESOURCE_TYPES: dict[
    tuple[str, str],
    list[str],
] = {

    #
    # EC2
    #

    (
        "ec2",
        "DescribeImages",
    ): [
        "image",
    ],

    (
        "ec2",
        "DescribeInstanceStatus",
    ): [
        "instance",
    ],

    (
        "ec2",
        "DescribeAddresses",
    ): [
        "elastic-ip",
    ],
    (
        "ec2",
        "DescribeInstances",
    ): [
        "instance",
    ],

    (
        "ec2",
        "DescribeVolumes",
    ): [
        "volume",
    ],
}
