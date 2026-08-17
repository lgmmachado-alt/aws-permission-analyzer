from __future__ import annotations

from .base import ResourceExtractor

from .ec2 import EC2ResourceExtractor
from .iam import IAMResourceExtractor
from .generic import GenericResourceExtractor


DEFAULT_EXTRACTORS: list[ResourceExtractor] = [

    #
    # EC2
    #
    EC2ResourceExtractor(),

    #
    # IAM
    #
    IAMResourceExtractor(),

    #
    # Fallback
    #
    GenericResourceExtractor(),

]
