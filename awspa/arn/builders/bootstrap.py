"""
AWS Permission Analyzer

ARN Builder Registry Bootstrap.
"""

from __future__ import annotations

from awspa.arn.builders import dynamodb
from awspa.arn.builders import ec2
from awspa.arn.builders import iam
from awspa.arn.builders import kms
from awspa.arn.builders import logs
from awspa.arn.builders import s3
from awspa.arn.builders import sns
from awspa.arn.builders import sqs
from awspa.arn.builders import ssm
import awspa.arn.builders.lambda_builder as lambda_builder

from .ec2 import EC2Arn
from .registry import BuilderRegistry


def create_registry() -> BuilderRegistry:
    """
    Creates and initializes the BuilderRegistry.
    """

    registry = BuilderRegistry()

    #
    # EC2
    #
    registry.register_all(
        EC2Arn.BUILDERS
    )

    #
    # Lambda
    #
    registry.register(
        "lambda.function",
        lambda_builder.function,
    )

    #
    # CloudWatch Logs
    #
    registry.register(
        "logs.log-group",
        logs.log_group,
    )

    #
    # SNS
    #
    registry.register(
        "sns.topic",
        sns.topic,
    )

    #
    # SQS
    #
    registry.register(
        "sqs.queue",
        sqs.queue,
    )

    #
    # DynamoDB
    #
    registry.register(
        "dynamodb.table",
        dynamodb.table,
    )

    #
    # S3 / KMS / SSM / IAM
    #
    registry.register_all(
        s3.BUILDERS
    )

    registry.register_all(
        kms.BUILDERS
    )

    registry.register_all(
        ssm.BUILDERS
    )

    registry.register_all(
        iam.BUILDERS
    )

    return registry
