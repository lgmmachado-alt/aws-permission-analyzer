"""
Automatic CloudTrail path resolution.

Fallback paths used when no explicit mapping exists.
"""

from __future__ import annotations


AUTO_PATHS: dict[str, list[str]] = {

    #
    # S3
    #

    "bucket": [

        "requestParameters.bucketName",
        "requestParameters.bucket",

        "responseElements.bucketName",

        "resources[].ARN",
        "resources[].arn",
    ],

    "object": [

        "requestParameters.key",

        "requestParameters.objectKey",

        "requestParameters.keyName",

        "resources[].ARN",
        "resources[].arn",
    ],

    #
    # KMS
    #

    "key": [

        "requestParameters.keyId",

        "responseElements.keyId",

        "responseElements.keyMetadata.keyId",

        "resources[].ARN",
    ],

    #
    # IAM
    #

    "role": [

        "requestParameters.roleName",

        "requestParameters.role",

        "resources[].ARN",
    ],

    "user": [

        "requestParameters.userName",

        "requestParameters.user",

        "resources[].ARN",
    ],

    "policy": [

        "requestParameters.policyArn",

        "requestParameters.policyName",

        "resources[].ARN",
    ],

    #
    # SSM
    #

    "parameter": [

        "requestParameters.name",

        "requestParameters.parameter",

        "requestParameters.parameterName",

        "resources[].ARN",
    ],

    #
    # Logs
    #

    "log-group": [

        "requestParameters.logGroupName",

        "requestParameters.logGroup",

        "resources[].ARN",
    ],

    #
    # Lambda
    #

    "function": [

        "requestParameters.functionName",

        "requestParameters.function",

        "resources[].ARN",
    ],

    #
    # DynamoDB
    #

    "table": [

        "requestParameters.tableName",

        "resources[].ARN",
    ],

}
