"""
AWS Permission Analyzer

ARN Resolution Models.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ExtractedResource:
    """
    Resource extracted from a CloudTrail event.
    """

    resource_type: str

    identifier: str

    arn: str


@dataclass(slots=True, frozen=True)
class ExtractionResult:
    """
    Result returned by an ARN extractor.
    """

    extractor: str

    resources: list[ExtractedResource]
