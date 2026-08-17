from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class PolicyDebugger:

    DEBUG_DIR = Path("output/debug")
    LOG_FILE = DEBUG_DIR / "debug.log"

    @staticmethod
    def log(message: str) -> None:

        PolicyDebugger.DEBUG_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        with PolicyDebugger.LOG_FILE.open(
            "a",
            encoding="utf-8",
        ) as fp:
            fp.write(message + "\n")

    @staticmethod
    def dump_index(
        index: dict[str, set[str]],
        filename: str,
    ) -> None:

        PolicyDebugger.log("dump_index()")

        data = {
            action: sorted(resources)
            for action, resources in sorted(index.items())
        }

        PolicyDebugger._write_json(
            filename,
            data,
        )

    @staticmethod
    def dump_groups(
        groups: list[Any],
        filename: str,
    ) -> None:

        PolicyDebugger.log(f"dump_groups() -> {filename}")

        data = []

        for group in groups:
            data.append(
                {
                    "actions": sorted(group.actions),
                    "resources": sorted(group.resources),
                }
            )

        PolicyDebugger._write_json(
            filename,
            data,
        )

    @staticmethod
    def dump_statements(
        statements: list[Any],
        filename: str,
    ) -> None:

        PolicyDebugger.log(f"dump_statements() -> {filename}")

        data = []

        for statement in statements:

            actions = statement.actions
            resources = statement.resources

            if isinstance(actions, str):
                actions = [actions]

            if isinstance(resources, str):
                resources = [resources]

            data.append(
                {
                    "actions": sorted(actions),
                    "resources": sorted(resources),
                }
            )

        PolicyDebugger._write_json(
            filename,
            data,
        )

    @staticmethod
    def _write_json(
        filename: str,
        data: Any,
    ) -> None:

        path = Path(filename)

        PolicyDebugger.log(f"Writing: {path.resolve()}")

        path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with path.open(
            "w",
            encoding="utf-8",
        ) as fp:
            json.dump(
                data,
                fp,
                indent=2,
                ensure_ascii=False,
            )

        PolicyDebugger.log("OK")
