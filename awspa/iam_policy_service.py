from __future__ import annotations

import json
import urllib.parse
from collections import defaultdict
from awspa.utils.debug_exporter import DebugExporter
from awspa.action_resolver import ActionResolver
from awspa.iam_session import IAMSession
from awspa.policy_models import GrantedPermission


class IAMPolicyService:

    def __init__(self, session: IAMSession):

        self.iam = session.client("iam")
        self.resolver = ActionResolver()

    # ---------------------------------------------------------

    def get_permissions(
        self,
        username: str,
    ) -> list[GrantedPermission]:

        permissions: dict[str, GrantedPermission] = {}

        #
        # 1. USER ATTACHED POLICIES
        #

        self._load_attached_policies(username, permissions)

        #
        # 2. INLINE USER POLICIES
        #

        self._load_inline_policies(username, permissions)

        #
        # 3. GROUP POLICIES
        #

        self._load_group_policies(username, permissions)

        print("=" * 80)
        print("PERMISSIONS LOADED")
        print("=" * 80)

        for permission in sorted(
            permissions.values(),
            key=lambda p: p.action,
        ):
            print(
                f"{permission.action:<50}"
                f" wildcard={permission.wildcard}"
                f" expanded={permission.expanded}"
            )
        DebugExporter.dump(
            "01_permissions.json",
            [
                {
                    "action": permission.action,
                    "effect": permission.effect,
                    "resource": permission.resource,
                    "wildcard": permission.wildcard,
                    "expanded": permission.expanded,
                    "condition": permission.condition,
                    "sources": [
                        {
                            "policy_name": source.policy_name,
                            "policy_type": source.policy_type,
                            "source": source.source,
                        }
                        for source in permission.sources
                    ],
                }
                for permission in permissions.values()
            ],
        )
        return sorted(
            permissions.values(),
            key=lambda p: p.action,
        )

    # ---------------------------------------------------------

    def _load_attached_policies(
        self,
        username: str,
        permissions: dict[str, GrantedPermission],
    ) -> None:

        paginator = self.iam.get_paginator(
            "list_attached_user_policies"
        )

        for page in paginator.paginate(UserName=username):

            for policy in page.get("AttachedPolicies", []):

                self._read_managed_policy(
                    permissions,
                    policy["PolicyArn"],
                    policy["PolicyName"],
                    source="ManagedUser",
                )

    # ---------------------------------------------------------

    def _load_inline_policies(
        self,
        username: str,
        permissions: dict[str, GrantedPermission],
    ) -> None:

        paginator = self.iam.get_paginator(
            "list_user_policies"
        )

        for page in paginator.paginate(UserName=username):

            for policy_name in page.get("PolicyNames", []):

                response = self.iam.get_user_policy(
                    UserName=username,
                    PolicyName=policy_name,
                )

                document = response["PolicyDocument"]

                self._read_policy_document(
                    permissions=permissions,
                    document=document,
                    policy_name=policy_name,
                    source="InlineUser",
                )

    # ---------------------------------------------------------

    def _load_group_policies(
        self,
        username: str,
        permissions: dict[str, GrantedPermission],
    ) -> None:

        groups = self.iam.list_groups_for_user(
            UserName=username
        )

        for group in groups.get("Groups", []):

            group_name = group["GroupName"]

            #
            # Attached managed policies
            #

            paginator = self.iam.get_paginator(
                "list_attached_group_policies"
            )

            for page in paginator.paginate(GroupName=group_name):

                for policy in page.get("AttachedPolicies", []):

                    self._read_managed_policy(
                        permissions,
                        policy["PolicyArn"],
                        policy["PolicyName"],
                        source=f"Group:{group_name}",
                    )

            #
            # Inline group policies
            #

            paginator = self.iam.get_paginator(
                "list_group_policies"
            )

            for page in paginator.paginate(GroupName=group_name):

                for policy_name in page.get("PolicyNames", []):

                    response = self.iam.get_group_policy(
                        GroupName=group_name,
                        PolicyName=policy_name,
                    )

                    document = response["PolicyDocument"]

                    self._read_policy_document(
                        permissions=permissions,
                        document=document,
                        policy_name=policy_name,
                        source=f"InlineGroup:{group_name}",
                    )

    # ---------------------------------------------------------

    def _read_managed_policy(
        self,
        permissions: dict[str, GrantedPermission],
        policy_arn: str,
        policy_name: str,
        source: str,
    ) -> None:

        policy = self.iam.get_policy(
            PolicyArn=policy_arn
        )["Policy"]

        version = self.iam.get_policy_version(
            PolicyArn=policy_arn,
            VersionId=policy["DefaultVersionId"],
        )["PolicyVersion"]

        document = version["Document"]

        self._read_policy_document(
            permissions=permissions,
            document=document,
            policy_name=policy_name,
            source=source,
        )

    # ---------------------------------------------------------

    def _read_policy_document(
        self,
        permissions: dict[str, GrantedPermission],
        document: dict,
        policy_name: str,
        source: str,
    ) -> None:

        if isinstance(document, str):
            document = json.loads(
                urllib.parse.unquote(document)
            )

        statements = document.get("Statement", [])

        if isinstance(statements, dict):
            statements = [statements]

        for statement in statements:

            if statement.get("Effect") != "Allow":
                continue

            actions = statement.get("Action", [])

            if isinstance(actions, str):
                actions = [actions]

            resource = statement.get("Resource", "*")

            if isinstance(resource, list):
                resource = ",".join(resource)

            condition = statement.get("Condition")

            for action in actions:

                expanded_actions = self.resolver.expand(action)
                if action.startswith("ec2:Describe") or action.startswith("logs:Describe"):
                    print("\n" + "=" * 80)
                    print(f"Original : {action}")
                    print("Expanded:")
                    for a in expanded_actions:
                        print(f"  {a}")

                #
                # DEBUG
                #


                wildcard = "*" in action

                for resolved_action in expanded_actions:

                    self._add_permission(
                        permissions=permissions,
                        action=resolved_action,
                        effect="Allow",
                        resource=resource,
                        policy_name=policy_name,
                        policy_type="IAM",
                        source=source,
                        condition=condition,
                        wildcard=wildcard,
                        expanded=(resolved_action != action),
                    )

    # ---------------------------------------------------------

    def _add_permission(
        self,
        permissions: dict[str, GrantedPermission],
        action: str,
        effect: str,
        resource: str,
        policy_name: str,
        policy_type: str,
        source: str,
        condition: dict | None,
        wildcard: bool,
        expanded: bool,
    ) -> None:

        if action not in permissions:

            permissions[action] = GrantedPermission(
                action=action,
                effect=effect,
                resource=resource,
                condition=condition,
                wildcard=wildcard,
                expanded=expanded,
            )

        permissions[action].add_source(
            policy_name=policy_name,
            policy_type=policy_type,
            source=source,
        )
