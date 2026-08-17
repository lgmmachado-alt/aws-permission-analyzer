"""
Manifest Builder.
"""

from __future__ import annotations

from datetime import datetime, UTC

from awspa.packer.models import (
    PackedPolicy,
    PackingResult,
)


class ManifestBuilder:
    """
    Builds the deployment manifest.
    """

    def build(
        self,
        result: PackingResult,
    ) -> dict:

        return {
            "generated_at": (
                datetime.now(UTC)
                .replace(microsecond=0)
                .isoformat()
            ),
            "identity": result.context.identity,
            "account_id": result.context.account_id,
            "policy_count": result.count,
            "total_size": result.total_size,
            "policies": [
                self._policy(policy)
                for policy in result.policies
            ],
        }

    def _policy(
        self,
        policy: PackedPolicy,
    ) -> dict:

        return {
            "index": policy.index,
            "file": policy.filename,
            "size": policy.size,
            "statements": len(
                policy.policy.statements
            ),
        }
