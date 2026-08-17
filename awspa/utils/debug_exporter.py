from pathlib import Path
import json


class DebugExporter:

    BASE = Path("output/debug")

    @classmethod
    def dump(cls, name, data):

        cls.BASE.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(
            cls.BASE / name,
            "w",
            encoding="utf8",
        ) as fp:

            json.dump(
                data,
                fp,
                indent=4,
                default=str,
            )
