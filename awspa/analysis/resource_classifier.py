from __future__ import annotations

from awspa.core.resource import Resource


class ResourceClassifier:
    """
    Extracts metadata from Resource objects.

    This class contains no business rules.
    """

    @staticmethod
    def service(resource: Resource) -> str | None:
        return resource.service or None

    @staticmethod
    def resource_type(resource: Resource) -> str | None:
        return resource.resource_type or None

    @staticmethod
    def region(resource: Resource) -> str | None:
        arn = resource.arn

        if not arn.startswith("arn:"):
            return None

        parts = arn.split(":", 5)

        if len(parts) < 4:
            return None

        return parts[3] or None

    @staticmethod
    def account(resource: Resource) -> str | None:
        arn = resource.arn

        if not arn.startswith("arn:"):
            return None

        parts = arn.split(":", 5)

        if len(parts) < 5:
            return None

        return parts[4] or None
