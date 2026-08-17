from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from pathlib import Path

from jinja2 import (
    Environment,
    FileSystemLoader,
)
from markupsafe import Markup


class ReportRenderer:

    def __init__(self):

        templates = (
            Path(__file__).parent
            / "templates"
        )

        self.env = Environment(

            loader=FileSystemLoader(
                templates
            ),

            autoescape=True,

        )

        #
        # Filtros personalizados
        #
        self.env.filters["tojson"] = self._tojson

    # ---------------------------------------------------------

    @staticmethod
    def _default(value):

        #
        # Dataclasses
        #
        if is_dataclass(value):
            return asdict(value)

        #
        # Objetos com método to_dict()
        #
        if hasattr(value, "to_dict"):
            return value.to_dict()

        #
        # Objetos com __dict__
        #
        if hasattr(value, "__dict__"):
            return value.__dict__

        return str(value)

    # ---------------------------------------------------------

    @staticmethod
    def _tojson(value, indent=2):

        return Markup(

            json.dumps(

                value,

                ensure_ascii=False,

                indent=indent,

                default=ReportRenderer._default,

            )

        )

    # ---------------------------------------------------------

    def render(
        self,
        template,
        **context,
    ):

        return self.env.get_template(
            template
        ).render(
            **context
        )
