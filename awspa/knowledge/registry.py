"""
AWS Permission Analyzer

Knowledge Registry.
"""

from __future__ import annotations

from awspa.knowledge.ec2 import EC2_ACTIONS
from awspa.knowledge.sts import STS_ACTIONS
from awspa.knowledge.resources import EC2_RESOURCES


class KnowledgeRegistry:
    """
    Central registry for AWS knowledge.
    """

    def __init__(self):

        self._resources = {

            "ec2": EC2_RESOURCES,

        }

        self._services = {

            "ec2": EC2_ACTIONS,

            "sts": STS_ACTIONS,

        }

    def lookup(
        self,
        service: str,
        action: str,
    ):

        service_actions = self._services.get(
            service.lower()
        )

        if service_actions is None:
            return None

        return service_actions.get(action)

    def resource(
        self,
        service: str,
        resource_type: str,
    ):

        service_resources = self._resources.get(
            service.lower()
        )

        if service_resources is None:
            return None

        return service_resources.get(
            resource_type
        )
