from __future__ import annotations

import json
from pathlib import Path

from ..models.action import Action


class CatalogWriter:

    def write(
        self,
        actions: list[Action],
        output: Path,
    ) -> None:

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        payload = []

        seen: set[str] = set()

        for action in sorted(
            actions,
            key=lambda a: a.action.lower(),
        ):

            if action.action in seen:
                continue

            seen.add(action.action)

            payload.append(
                {
                    "action": action.action,
                    "service": action.service,
                    "access_level": action.access_level,
                    "supports_resource": action.supports_resource,
                    "resource_types": [
                        {
                            "name": resource.name,
                            "arn_pattern": resource.arn_pattern,

                            #
                            # New metadata used by ResourceResolver
                            #
                            "builder": resource.builder,
                            "paths": resource.paths,
                        }
                        for resource in sorted(
                            action.resource_types,
                            key=lambda r: r.name,
                        )
                    ],
                    "supports_conditions": action.supports_conditions,
                    "condition_keys": sorted(
                        set(action.condition_keys),
                    ),
                    "dependent_actions": sorted(
                        set(action.dependent_actions),
                    ),
                    "description": action.description,
                }
            )

        output.write_text(
            json.dumps(
                payload,
                indent=4,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
