from __future__ import annotations

from awspa.optimizer.optimizer import Optimizer
from awspa.optimizer.optimization_result import OptimizationResult


class IAMActionOptimizer(Optimizer):
    """
    Normaliza ações IAM conhecidas para seus nomes oficiais.
    """

    name = "IAM Action Optimizer"

    _MAP = {
        "s3:getbucketreplication": "s3:GetReplicationConfiguration",
        "s3:getbucketlifecycle": "s3:GetLifecycleConfiguration",
        "s3:getbucketencryption": "s3:GetEncryptionConfiguration",
        "s3:listbuckets": "s3:ListAllMyBuckets",
    }

    def optimize(self, policy):

        for statement in policy.get("Statement", []):

            actions = statement.get("Action")

            if isinstance(actions, str):
                actions = [actions]

            statement["Action"] = [
                self._MAP.get(a.lower(), a)
                for a in actions
            ]

        return OptimizationResult(policy)
