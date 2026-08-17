from __future__ import annotations

import json
from pathlib import Path

from .models import LeastPrivilegePolicy


class LeastPrivilegeWriter:
    """
    Serializes a LeastPrivilegePolicy to an AWS IAM Policy JSON.
    """

    # ---------------------------------------------------------

    @staticmethod
    def _statement_to_dict(statement) -> dict:
        """
        Converts an internal Statement object into an IAM JSON statement.
        """

        #
        # Remove duplicated actions.
        #
        actions = sorted(set(statement.actions))

        if not actions:
            raise ValueError(
                f"Statement '{statement.sid}' contains no actions."
            )

        document = {
            "Sid": statement.sid,
            "Effect": statement.effect,
            "Action": actions,
        }

        #
        # Normalize resources.
        #
        resources = sorted(set(statement.resources))

        #
        # AWS IAM never accepts an empty Resource list.
        #
        if not resources:
            document["Resource"] = "*"

        elif len(resources) == 1:
            document["Resource"] = resources[0]

        else:
            document["Resource"] = resources

        #
        # Conditions.
        #
        if statement.conditions:
            document["Condition"] = statement.conditions

        return document

    # ---------------------------------------------------------

    def write(
        self,
        policy: LeastPrivilegePolicy,
        filename: str = "output/least_privilege.json",
    ) -> str:

        statements = []

        for statement in policy.statements:
            statements.append(
                self._statement_to_dict(statement)
            )

        if not statements:
            raise ValueError(
                "Generated policy contains no statements."
            )

        document = {
            "Version": "2012-10-17",
            "Statement": statements,
        }

        Path(filename).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            filename,
            "w",
            encoding="utf-8",
        ) as fp:

            json.dump(
                document,
                fp,
                indent=4,
                ensure_ascii=False,
            )

        return filename
