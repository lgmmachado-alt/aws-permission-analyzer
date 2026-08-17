"""
AWS Permission Analyzer

ARN Classification Model.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ArnClassification:
    """
    Classification metadata associated with one ARN.

    This model does not change the ARN itself.
    It only describes characteristics that may be
    useful for optimization and reporting.
    """

    #
    # Original ARN
    #
    arn: str

    #
    # Resource family.
    #
    # Examples:
    #   AWSReservedSSO
    #   AWSServiceRoleFor
    #   StackSet
    #   ControlTower
    #
    family: str | None = None

    #
    # Wildcard representation, when safe.
    #
    wildcard: str | None = None

    #
    # Indicates whether the ARN may be compacted.
    #
    compressible: bool = False

    #
    # Confidence of the classification.
    #
    # 1.0 = deterministic
    # 0.0 = unknown
    #
    confidence: float = 1.0
