"""
AWS Permission Analyzer

Resource Models

Modelos utilizados pelo Resource Resolver.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from awspa.models import CloudTrailEvent


# ======================================================================
# Resource Reference
# ======================================================================


@dataclass(slots=True)
class ResourceReference:
    """
    Represents one AWS resource identified from CloudTrail.
    """

    arn: str

    service: str

    resource_type: str

    resource_id: str

    account: str

    region: str


# ======================================================================
# Resource Extraction Result
# ======================================================================


@dataclass(slots=True)
class ResourceExtractionResult:
    """
    Result returned by one extractor.
    """

    permission: str

    resources: list[ResourceReference] = field(
        default_factory=list
    )

    events: list[CloudTrailEvent] = field(
        default_factory=list
    )


# ======================================================================
# Action Metadata
# ======================================================================


@dataclass(slots=True)
class ActionMetadata:
    """
    Metadata describing one IAM Action.

    This catalog is the single source of truth used by the
    Permission Analyzer to determine how each AWS IAM action
    behaves.
    """

    # -----------------------------------------------------------------
    # Action identity
    # -----------------------------------------------------------------

    action: str

    service: str

    extractor: str

    # -----------------------------------------------------------------
    # Resource behavior
    # -----------------------------------------------------------------

    resource_type: str = ""

    resource_supported: bool = True

    wildcard_only: bool = False

    # -----------------------------------------------------------------
    # Classification
    # -----------------------------------------------------------------

    access_level: str = ""

    # -----------------------------------------------------------------
    # Future capabilities
    # -----------------------------------------------------------------

    cloudtrail_event: bool = True

    supports_conditions: bool = False

    # -----------------------------------------------------------------
    # Documentation
    # -----------------------------------------------------------------

    description: str = ""


# ======================================================================
# ARN Parts
# ======================================================================


@dataclass(slots=True)
class ArnParts:
    """
    Internal structure used by ArnBuilder.
    """

    partition: str = "aws"

    service: str = ""

    region: str = ""

    account: str = ""

    resource: str = ""

    resource_type: str = ""

    separator: str = "/"

    # ---------------------------------------------------------

    def build(self) -> str:

        resource = self.resource

        if self.resource_type:

            resource = (
                f"{self.resource_type}"
                f"{self.separator}"
                f"{resource}"
            )

        return (
            f"arn:{self.partition}:"
            f"{self.service}:"
            f"{self.region}:"
            f"{self.account}:"
            f"{resource}"
        )
