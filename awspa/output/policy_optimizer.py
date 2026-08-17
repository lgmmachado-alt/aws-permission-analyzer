"""
AWS Permission Analyzer

Policy Optimizer.
"""

from __future__ import annotations

from awspa.output.models import IAMPolicy


class PolicyOptimizer:
    """
    Performs post-processing optimizations
    on generated IAM policies.
    """

    def optimize(
        self,
        policy: IAMPolicy,
    ) -> IAMPolicy:

        #
        # Future optimizations
        #
        return policy
