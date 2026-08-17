from __future__ import annotations

import re
from collections import OrderedDict
from dataclasses import dataclass
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_URL = (
    "https://docs.aws.amazon.com/"
    "service-authorization/latest/reference/"
)

INDEX_PAGE = urljoin(
    BASE_URL,
    "reference_policies_actions-resources-contextkeys.html",
)


@dataclass(slots=True, frozen=True)
class ServiceReference:
    """
    Represents one AWS Service Authorization page.
    """

    service: str
    title: str
    url: str


class ServiceDiscovery:

    def __init__(
        self,
        timeout: int = 30,
    ) -> None:

        self._timeout = timeout

    def discover(self) -> list[ServiceReference]:

        response = requests.get(
            INDEX_PAGE,
            timeout=self._timeout,
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser",
        )

        services: OrderedDict[
            str,
            ServiceReference,
        ] = OrderedDict()

        for link in soup.find_all(
            "a",
            href=True,
        ):

            href = link["href"]

            if "list_" not in href:
                continue

            if not href.endswith(".html"):
                continue

            href = href.lstrip("./")

            #
            # Default: service name comes from the file name.
            #
            service = (
                href
                .removeprefix("list_")
                .removesuffix(".html")
            )

            #
            # AWS displays the official IAM namespace between
            # parentheses, for example:
            #
            # AWS Elastic Load Balancing (elasticloadbalancing)
            #
            text = link.get_text(
                " ",
                strip=True,
            )

            match = re.search(
                r"\(([^)]+)\)",
                text,
            )

            if match:
                service = (
                    match
                    .group(1)
                    .strip()
                    .lower()
                )

            reference = ServiceReference(
                service=service,
                title=text,
                url=urljoin(
                    BASE_URL,
                    href,
                ),
            )

            #
            # Some IAM namespaces have multiple documentation pages.
            #
            # Example:
            #
            # list_elb.html
            # list_elbv2.html
            #
            # Both represent:
            #
            # elasticloadbalancing
            #
            # Prefer ELBv2 because it is usually the most complete.
            #
            existing = services.get(service)

            if existing is not None:

                if (
                    "elbv2"
                    in reference.url.lower()
                ):
                    services[service] = reference

                continue

            services[service] = reference

        discovered = sorted(
            services.values(),
            key=lambda s: s.service,
        )

        print(
            f"Discovered services: {len(discovered)}"
        )

        return discovered
