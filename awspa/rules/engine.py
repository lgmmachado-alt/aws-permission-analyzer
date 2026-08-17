"""
AWS Permission Analyzer

IAM Rule Engine.
"""

from __future__ import annotations


class RuleEngine:
    """
    Executes validation rules over IAM policy statements.
    """

    def validate(
        self,
        metadata,
        statement: dict,
    ) -> list[str]:

        errors: list[str] = []

        #
        # Action ainda não cadastrada na Knowledge Base.
        # Não interrompe a geração da política.
        #
        if metadata is None:

            action = statement.get("Action")

            if isinstance(action, list):
                action = ", ".join(action)


            return errors

        #
        # Actions que obrigatoriamente utilizam
        # Resource="*"
        #
        if metadata.wildcard_only:

            resource = statement.get("Resource", [])

            if isinstance(resource, str):
                resource = [resource]

            if resource != ["*"]:

                errors.append(
                    (
                        f"{metadata.service}:{metadata.action} "
                        'must use Resource="*"'
                    )
                )

        return errors
