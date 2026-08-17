from __future__ import annotations

from .base import ResourceExtractor
from .ec2 import EC2ResourceExtractor
from .generic import GenericResourceExtractor
from .iam import IAMResourceExtractor

DEFAULT_EXTRACTORS: list[ResourceExtractor] = [

    EC2ResourceExtractor(),

    IAMResourceExtractor(),

    GenericResourceExtractor(),

]
