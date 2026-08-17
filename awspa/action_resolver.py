"""
AWS Permission Analyzer

Action Resolver

Expande ações IAM contendo wildcards.

Exemplos:

ec2:*            -> todas as ações EC2
kms:Get*         -> todas as ações kms iniciadas por Get
iam:Create*      -> todas as ações iam iniciadas por Create
s3:GetObject     -> permanece igual
"""

from __future__ import annotations

import fnmatch
import json
from pathlib import Path


class ActionResolver:

    def __init__(self):

        database = (
            Path(__file__).parent
            / "knowledge"
            / "aws_actions.json"
        )

        if not database.exists():

            raise FileNotFoundError(
                f"Action database not found: {database}"
            )

        with database.open(
            "r",
            encoding="utf-8"
        ) as fp:

            self.database = json.load(fp)

    # -------------------------------------------------------------

    def expand(
        self,
        action: str,
    ) -> list[str]:
        """
        Expande uma Action IAM.

        ec2:*          -> todas as ações EC2
        kms:Get*       -> todas as ações Get do KMS
        iam:PassRole   -> permanece igual
        """

        #
        # Não possui wildcard
        #
        if "*" not in action:

            return [action]

        if ":" not in action:

            return [action]

        service, pattern = action.split(
            ":",
            1,
        )

        actions = self.database.get(service)

        if actions is None:

            #
            # Serviço desconhecido
            #
            return [action]

        expanded = []

        for candidate in actions:

            # Ignora wildcards presentes na base
            # (Describe*, Get*, List*, etc.)
            if "*" in candidate:
                continue

            if fnmatch.fnmatch(
                candidate,
                pattern
            ):

                expanded.append(
                    f"{service}:{candidate}"
                )

        expanded.sort()

        return expanded

    # -------------------------------------------------------------

    def expand_many(
        self,
        actions: list[str],
    ) -> list[str]:
        """
        Expande uma lista de Actions.
        """

        permissions = set()

        for action in actions:

            permissions.update(
                self.expand(action)
            )

        return sorted(permissions)
