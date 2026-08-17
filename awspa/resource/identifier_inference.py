"""
AWS Permission Analyzer

Infer AWS resource identifiers from CloudTrail documents.
"""

from __future__ import annotations

import re
from typing import Any


class ResourceIdentifierInference:
    """
    Infers resource identifiers from arbitrary CloudTrail JSON.

    This component does not know about IAM actions or ARN builders.
    It only answers:

        "Which values in this document look like identifiers
         for this AWS resource type?"
    """

    _PATTERNS: dict[str, tuple[re.Pattern[str], ...]] = {
        "instance": (
            re.compile(r"^i-[0-9a-fA-F]{8,32}$"),
        ),
        "volume": (
            re.compile(r"^vol-[0-9a-fA-F]{8,32}$"),
        ),
        "snapshot": (
            re.compile(r"^snap-[0-9a-fA-F]{8,32}$"),
        ),
        "image": (
            re.compile(r"^ami-[0-9a-fA-F]{8,32}$"),
        ),
        "subnet": (
            re.compile(r"^subnet-[0-9a-fA-F]{8,32}$"),
        ),
        "vpc": (
            re.compile(r"^vpc-[0-9a-fA-F]{8,32}$"),
        ),
        "security-group": (
            re.compile(r"^sg-[0-9a-fA-F]{8,32}$"),
        ),
        "network-interface": (
            re.compile(r"^eni-[0-9a-fA-F]{8,32}$"),
        ),
        "route-table": (
            re.compile(r"^rtb-[0-9a-fA-F]{8,32}$"),
        ),
        "internet-gateway": (
            re.compile(r"^igw-[0-9a-fA-F]{8,32}$"),
        ),
        "natgateway": (
            re.compile(r"^nat-[0-9a-fA-F]{8,32}$"),
        ),
        "transit-gateway": (
            re.compile(r"^tgw-[0-9a-fA-F]{8,32}$"),
        ),
        "transit-gateway-attachment": (
            re.compile(r"^tgw-attach-[0-9a-fA-F]{8,32}$"),
        ),
        "transit-gateway-route-table": (
            re.compile(r"^tgw-rtb-[0-9a-fA-F]{8,32}$"),
        ),
        "transit-gateway-connect-peer": (
            re.compile(r"^tgw-connect-peer-[0-9a-fA-F]{8,32}$"),
        ),
        "vpc-peering-connection": (
            re.compile(r"^pcx-[0-9a-fA-F]{8,32}$"),
        ),
        "network-acl": (
            re.compile(r"^acl-[0-9a-fA-F]{8,32}$"),
        ),
        "dhcp-options": (
            re.compile(r"^dopt-[0-9a-fA-F]{8,32}$"),
        ),
        "elastic-ip": (
            re.compile(r"^eipalloc-[0-9a-fA-F]{8,32}$"),
            re.compile(
                r"^(?:\d{1,3}\.){3}\d{1,3}$"
            ),
        ),
        "key-pair": (
            re.compile(r"^key-[0-9a-fA-F]{8,32}$"),
        ),
        "launch-template": (
            re.compile(r"^lt-[0-9a-fA-F]{8,32}$"),
        ),
        "placement-group": (
            re.compile(r"^[a-zA-Z0-9._-]{1,255}$"),
        ),
        "prefix-list": (
            re.compile(r"^pl-[0-9a-fA-F]{8,32}$"),
        ),
        "ipam": (
            re.compile(r"^ipam-[0-9a-fA-F]{8,32}$"),
        ),
        "ipam-pool": (
            re.compile(r"^ipam-pool-[0-9a-fA-F]{8,32}$"),
        ),
        "ipam-scope": (
            re.compile(r"^ipam-scope-[0-9a-fA-F]{8,32}$"),
        ),
        "client-vpn-endpoint": (
            re.compile(r"^cvpn-endpoint-[0-9a-fA-F]{8,32}$"),
        ),
        "vpn-gateway": (
            re.compile(r"^vgw-[0-9a-fA-F]{8,32}$"),
        ),
        "customer-gateway": (
            re.compile(r"^cgw-[0-9a-fA-F]{8,32}$"),
        ),
        "carrier-gateway": (
            re.compile(r"^cagw-[0-9a-fA-F]{8,32}$"),
        ),
        "egress-only-internet-gateway": (
            re.compile(r"^eigw-[0-9a-fA-F]{8,32}$"),
        ),
        "vpc-endpoint": (
            re.compile(r"^vpce-[0-9a-fA-F]{8,32}$"),
        ),
        "vpc-endpoint-service": (
            re.compile(r"^vpce-svc-[0-9a-fA-F]{8,32}$"),
        ),
        "flow-log": (
            re.compile(r"^fl-[0-9a-fA-F]{8,32}$"),
        ),
        "traffic-mirror-filter": (
            re.compile(r"^tmf-[0-9a-fA-F]{8,32}$"),
        ),
        "traffic-mirror-session": (
            re.compile(r"^tms-[0-9a-fA-F]{8,32}$"),
        ),
        "traffic-mirror-target": (
            re.compile(r"^tmt-[0-9a-fA-F]{8,32}$"),
        ),
        "network-insights-path": (
            re.compile(r"^nip-[0-9a-fA-F]{8,32}$"),
        ),
        "route-server": (
            re.compile(r"^rs-[0-9a-fA-F]{8,32}$"),
        ),
        "route-server-endpoint": (
            re.compile(r"^rse-[0-9a-fA-F]{8,32}$"),
        ),
        "verified-access-group": (
            re.compile(r"^vag-[0-9a-fA-F]{8,32}$"),
        ),
        "verified-access-instance": (
            re.compile(r"^vai-[0-9a-fA-F]{8,32}$"),
        ),
        "verified-access-endpoint": (
            re.compile(r"^vae-[0-9a-fA-F]{8,32}$"),
        ),
    }

    @classmethod
    def infer(
        cls,
        resource_type: str,
        document: dict[str, Any],
    ) -> list[str]:
        """
        Return identifiers matching the requested resource type.
        """

        patterns = cls._PATTERNS.get(
            resource_type.lower()
        )

        if not patterns:
            return []

        values: list[str] = []

        cls._collect(
            value=document,
            patterns=patterns,
            values=values,
        )

        return cls._unique(values)

    @classmethod
    def _collect(
        cls,
        value: Any,
        patterns: tuple[re.Pattern[str], ...],
        values: list[str],
    ) -> None:

        if isinstance(value, dict):

            for child in value.values():

                cls._collect(
                    value=child,
                    patterns=patterns,
                    values=values,
                )

            return

        if isinstance(value, list):

            for child in value:

                cls._collect(
                    value=child,
                    patterns=patterns,
                    values=values,
                )

            return

        if not isinstance(value, str):
            return

        candidate = value.strip()

        if not candidate:
            return

        if cls._matches(
            candidate,
            patterns,
        ):
            values.append(candidate)

    @staticmethod
    def _matches(
        value: str,
        patterns: tuple[re.Pattern[str], ...],
    ) -> bool:

        return any(
            pattern.fullmatch(value)
            for pattern in patterns
        )

    @staticmethod
    def _unique(
        values: list[str],
    ) -> list[str]:

        result: list[str] = []
        seen: set[str] = set()

        for value in values:

            if value in seen:
                continue

            seen.add(value)
            result.append(value)

        return result
