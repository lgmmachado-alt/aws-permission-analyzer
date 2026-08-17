"""
AWS Permission Analyzer

STS Knowledge.
"""

from __future__ import annotations

from awspa.knowledge.models import ActionMetadata


STS_ACTIONS = {

    "GetCallerIdentity":

        ActionMetadata(

            service="sts",

            action="GetCallerIdentity",

            supports_resource=False,

            resource_type=None,

            wildcard_only=True,

            dependent_actions=[],

            notes="",

        ),

}
