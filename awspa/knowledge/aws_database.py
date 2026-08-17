from __future__ import annotations

import json
from pathlib import Path


class ActionDatabase:
    def __init__(self):
        path = Path(__file__).parent / "aws_actions.json"

        with open(path, "r", encoding="utf-8") as f:
            self._actions = json.load(f)

        self._validate()

    def _validate(self):
        errors = []

        for service, actions in self._actions.items():
            for action in actions:
                if "*" in action:
                    errors.append(f"{service}:{action}")

        if errors:
            raise ValueError(
                "Wildcard actions are not allowed inside aws_actions.json\n\n"
                + "\n".join(errors)
            )

    def get_actions(self, service: str):
        return self._actions.get(service.lower(), [])
