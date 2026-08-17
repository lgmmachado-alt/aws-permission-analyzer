"""
AWS ARN package.

Concrete ARN builders are located under:

    awspa.arn.builders
"""

from .builders.ec2 import EC2Arn


__all__ = [
    "EC2Arn",
]
