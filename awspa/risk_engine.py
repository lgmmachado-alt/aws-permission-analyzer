from __future__ import annotations

from awspa.policy_models import GrantedPermission, PermissionRisk


class RiskEngine:

    #
    # Tabela simples e estável (SEM overengineering)
    #
    HIGH_RISK_ACTIONS = {
        "iam:*",
        "sts:AssumeRole",
        "iam:PassRole",
        "ec2:CreateInstance",
        "ec2:RunInstances",
        "s3:PutBucketPolicy",
        "kms:CreateKey",
        "kms:PutKeyPolicy",
        "lambda:CreateFunction",
        "lambda:UpdateFunctionCode",
    }

    MEDIUM_RISK_PREFIXES = (
        "ec2:",
        "iam:",
        "s3:",
        "lambda:",
        "kms:",
        "eks:",
    )

    # ------------------------------------------------------------

    def evaluate(self, permission: GrantedPermission) -> PermissionRisk:

        action = permission.action

        #
        # HIGH RISK
        #
        if action in self.HIGH_RISK_ACTIONS or action.endswith("*"):

            return PermissionRisk(
                level="High",
                score=90,
                reason="High privilege or wildcard action",
            )

        #
        # MEDIUM RISK
        #
        if action.startswith(self.MEDIUM_RISK_PREFIXES):

            return PermissionRisk(
                level="Medium",
                score=60,
                reason="Privileged AWS service action",
            )

        #
        # LOW RISK
        #
        return PermissionRisk(
            level="Low",
            score=20,
            reason="Non-privileged or read-only action",
        )

    # ------------------------------------------------------------

    def process(self, permissions: list[GrantedPermission]) -> list[GrantedPermission]:

        for perm in permissions:

            perm.risk = self.evaluate(perm)

            #
            # Recommendation layer (simples e estável)
            #
            if perm.risk.level == "High":
                perm.recommendation = "Review immediately - reduce scope"

            elif perm.risk.level == "Medium":
                perm.recommendation = "Validate usage and necessity"

            else:
                perm.recommendation = "No immediate action required"

        return permissions
