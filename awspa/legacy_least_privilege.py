"""
AWS Permission Analyzer

Least Privilege Generator
"""

from __future__ import annotations

import json
from collections import defaultdict

from awspa.permission_models import PermissionResult


class LeastPrivilegeGenerator:

    """
    Gera automaticamente uma IAM Policy
    baseada nas permissões efetivamente utilizadas.
    """

    # -------------------------------------------------------------

    def build(
        self,
        permissions: list[PermissionResult],
    ) -> dict:

        statements = defaultdict(list)

        for result in permissions:

            permission = result.permission

            #
            # Apenas permissões utilizadas.
            #

            if not result.used:
                continue

            #
            # Apenas Allow.
            #

            if permission.effect != "Allow":
                continue

            resource = permission.resource or "*"

            statements[resource].append(
                permission.action
            )

        policy = {

            "Version": "2012-10-17",

            "Statement": []

        }

        sid = 1

        for resource, actions in sorted(statements.items()):

            policy["Statement"].append(

                {

                    "Sid": f"Statement{sid}",

                    "Effect": "Allow",

                    "Action": sorted(set(actions)),

                    "Resource": resource

                }

            )

            sid += 1

        return policy

    # -------------------------------------------------------------

    @staticmethod
    def save(
        policy: dict,
        filename: str,
    ) -> None:

        with open(
            filename,
            "w",
            encoding="utf-8",
        ) as fp:

            json.dump(
                policy,
                fp,
                indent=4,
                ensure_ascii=False,
            )
