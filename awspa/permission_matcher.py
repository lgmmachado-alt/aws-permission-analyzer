from __future__ import annotations

from collections import defaultdict
from fnmatch import fnmatch

from awspa.models import ResourceReference
from awspa.permission_models import PermissionResult


class PermissionMatcher:

    def __init__(self):
        self._events = defaultdict(list)
        self._services = defaultdict(list)

    # ---------------------------------------------------------

    @staticmethod
    def _permission(event):

        permission = getattr(
            event,
            "permission",
            None,
        )

        return permission.lower() if permission else None

    # ---------------------------------------------------------

    @staticmethod
    def _resource_arn(event):

        for attribute in (
            "resource_arn",
            "resourceArn",
            "arn",
        ):

            value = getattr(
                event,
                attribute,
                None,
            )

            if value:
                return value

        return None

    # ---------------------------------------------------------

    @staticmethod
    def _populate_result(
        result: PermissionResult,
        events,
    ) -> PermissionResult:

        result.events = list(events)
        result.resources = []

        #
        # Ações realmente observadas
        #
        result.observed_actions = sorted(
            {
                PermissionMatcher._permission(event)
                for event in events
                if PermissionMatcher._permission(event)
            }
        )

        #
        # Resources
        #
        seen = set()

        for event in events:

            resources = getattr(event, "resources", None)

            if resources:

                for resource in resources:

                    #
                    # Compatibilidade com dict
                    #
                    if isinstance(resource, dict):

                        arn = resource.get("arn")

                        if not arn:
                            continue

                        if arn in seen:
                            continue

                        seen.add(arn)

                        result.resources.append(
                            ResourceReference(
                                arn=arn,
                                service=resource.get(
                                    "service",
                                    event.service,
                                ),
                                resource_type=resource.get(
                                    "resource_type",
                                    "unknown",
                                ),
                                resource_id=resource.get(
                                    "resource_id",
                                    arn.split("/")[-1],
                                ),
                                account=resource.get(
                                    "account",
                                    event.account,
                                ),
                                region=resource.get(
                                    "region",
                                    event.aws_region or "",
                                ),
                            )
                        )

                        continue

                    #
                    # Compatibilidade com ResourceReference
                    #
                    arn = getattr(resource, "arn", None)

                    if not arn:
                        continue

                    if arn in seen:
                        continue

                    seen.add(arn)

                    result.resources.append(resource)

                continue

            #
            # Compatibilidade com a implementação atual
            #
            arn = PermissionMatcher._resource_arn(event)

            if not arn:
                continue

            if arn in seen:
                continue

            seen.add(arn)

            result.resources.append(
                ResourceReference(
                    arn=arn,
                    service=event.service,
                    resource_type="unknown",
                    resource_id=arn.split("/")[-1],
                    account=event.account,
                    region=event.aws_region or "",
                )
            )

        result.usage.used = True
        result.usage.event_count = len(events)

        if events:
            result.usage.last_used = max(
                event.event_time
                for event in events
            )

        return result

    # ---------------------------------------------------------

    def build(
        self,
        events,
    ):

        self._events.clear()
        self._services.clear()

        for event in events:

            permission = self._permission(event)

            if not permission:
                continue

            self._events[permission].append(event)

            service = permission.split(":", 1)[0]

            self._services[service].append(event)

    # ---------------------------------------------------------

    @staticmethod
    def _match(
        granted,
        observed,
    ):

        return fnmatch(
            observed,
            granted,
        )

    # ---------------------------------------------------------

    def apply(
        self,
        result: PermissionResult,
    ) -> PermissionResult:

        granted = result.permission.action.lower()

        #
        # Exact match
        #
        events = self._events.get(
            granted,
            [],
        )

        if events:

            return self._populate_result(
                result,
                events,
            )

        #
        # No wildcard
        #
        if "*" not in granted and "?" not in granted:

            return result

        #
        # Candidate events
        #
        if ":" in granted:

            service = granted.split(
                ":",
                1,
            )[0]

            candidates = self._services.get(
                service,
                [],
            )

        else:

            candidates = []

            for values in self._services.values():
                candidates.extend(values)

        matched = []

        for event in candidates:

            permission = self._permission(event)

            if not permission:
                continue

            if self._match(
                granted,
                permission,
            ):
                matched.append(event)

        if not matched:
            return result

        return self._populate_result(
            result,
            matched,
        )
