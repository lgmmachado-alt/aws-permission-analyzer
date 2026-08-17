"""
Policy Normalizer

Normaliza uma policy IAM antes da validação e exportação.

Responsabilidades:
- Remover statements inválidos
- Corrigir Resources vazios
- Remover Actions duplicadas
- Remover Resources duplicados
- Ordenar Actions
- Ordenar Resources
"""

from copy import deepcopy


class PolicyNormalizer:

    def normalize(self, policy: dict) -> dict:
        """
        Normaliza uma policy IAM.

        Parameters
        ----------
        policy : dict

        Returns
        -------
        dict
        """

        policy = deepcopy(policy)

        statements = []

        for statement in policy.get("Statement", []):

            normalized = self._normalize_statement(statement)

            if normalized is not None:
                statements.append(normalized)

        if not statements:
            raise ValueError("Policy contains no valid statements.")

        policy["Statement"] = statements

        return policy

    def _normalize_statement(self, statement: dict):

        statement = deepcopy(statement)

        actions = statement.get("Action")

        if not actions:
            return None

        actions = self._normalize_list(actions)

        if not actions:
            return None

        resources = statement.get("Resource", "*")

        if resources == []:
            resources = "*"

        elif isinstance(resources, list):
            resources = self._normalize_list(resources)

            if not resources:
                resources = "*"

        statement["Action"] = actions
        statement["Resource"] = resources

        return statement

    @staticmethod
    def _normalize_list(values):

        if not isinstance(values, list):
            return values

        return sorted(set(values))
