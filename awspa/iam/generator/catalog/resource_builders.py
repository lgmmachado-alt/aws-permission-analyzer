"""
Maps AWS resource types to BuilderRegistry builders.

The keys are AWS resource type names extracted from
the Service Authorization Reference.

The values must match the builder names registered
in BuilderRegistry.
"""

from __future__ import annotations

RESOURCE_BUILDERS: dict[str, str] = {

    #
    # IAM
    #
    "role": "iam.role",
    "user": "iam.user",
    "group": "iam.group",
    "policy": "iam.policy",
    "instance-profile": "iam.instance-profile",

    #
    # STS
    #
    "assumed-role": "sts.assumed-role",

    #
    # S3
    #
    "bucket": "s3.bucket",
    "object": "s3.object",
    "accesspoint": "s3.access-point",

    #
    # EC2
    #
    "instance": "ec2.instance",
    "volume": "ec2.volume",
    "snapshot": "ec2.snapshot",
    "image": "ec2.image",
    "subnet": "ec2.subnet",
    "vpc": "ec2.vpc",
    "security-group": "ec2.security-group",
    "network-interface": "ec2.network-interface",
    "key-pair": "ec2.key-pair",
    "elastic-ip": "ec2.elastic-ip",

    #
    # KMS
    #
    "key": "kms.key",

    #
    # Lambda
    #
    "function": "lambda.function",

    #
    # DynamoDB
    #
    "table": "dynamodb.table",

    #
    # RDS
    #
    "db": "rds.db",
    "cluster": "rds.cluster",

    #
    # SNS
    #
    "topic": "sns.topic",

    #
    # SQS
    #
    "queue": "sqs.queue",

    #
    # ECR
    #
    "repository": "ecr.repository",

    #
    # EFS
    #
    "file-system": "efs.file-system",

    #
    # Secrets Manager
    #
    "secret": "secretsmanager.secret",

    #
    # CloudWatch Logs
    #
    "log-group": "logs.log-group",

    #
    # EventBridge
    #
    "rule": "events.rule",
}
