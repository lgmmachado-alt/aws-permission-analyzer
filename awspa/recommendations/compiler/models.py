from __future__ import annotations

from dataclasses import dataclass, field


# ----------------------------------------------------------------------
# Recurso observado
# ----------------------------------------------------------------------


@dataclass(slots=True)
class ResourceEntry:
    """
    Recurso observado durante a análise.
    """

    arn: str
    service: str = ""
    resource_type: str = ""
    resource_id: str = ""


# ----------------------------------------------------------------------
# Ação observada
# ----------------------------------------------------------------------


@dataclass(slots=True)
class ActionEntry:

    action: str

    effect: str

    resources: list[ResourceEntry] = field(
        default_factory=list
    )

    resource_level: bool | None = None

    resource_types: list[str] = field(
        default_factory=list
    )

    access_level: str = ""


# ----------------------------------------------------------------------
# Grupo de Statement
# ----------------------------------------------------------------------


@dataclass(slots=True)
class StatementGroup:
    """
    Grupo de ações que compartilham exatamente
    o mesmo conjunto de recursos.
    """

    actions: list[str] = field(
        default_factory=list
    )

    resources: list[ResourceEntry] = field(
        default_factory=list
    )

    effect: str = "Allow"

    wildcard_only: bool = False

@dataclass(slots=True)
class ResourceActionSet:

    effect: str

    resource_types: set[str] = field(
        default_factory=set
    )

    actions: set[str] = field(
        default_factory=set
    )
