from __future__ import annotations

from awspa.identity import Identity
from awspa.identity_type import IdentityType


class IAMIdentityService:

    def __init__(self, session):

        self.sts = session.client("sts")
        self.iam = session.client("iam")

    # ---------------------------------------------------------

    def get_identity(
        self,
        identity_name: str,
    ) -> Identity | None:

        #
        # IAM USER
        #
        try:

            response = self.iam.get_user(
                UserName=identity_name,
            )

            user = response["User"]

            account_id = user["Arn"].split(":")[4]

            access_keys = []

            paginator = self.iam.get_paginator(
                "list_access_keys",
            )

            for page in paginator.paginate(
                UserName=identity_name,
            ):

                for key in page.get(
                    "AccessKeyMetadata",
                    [],
                ):

                    access_keys.append(
                        key["AccessKeyId"]
                    )

            return Identity(

                identity_type=IdentityType.IAM_USER,

                username=user["UserName"],

                arn=user["Arn"],

                principal_id=user["UserId"],

                account_id=account_id,

                access_keys=access_keys,

            )

        except Exception:

            pass

        #
        # ROLE / AWS SSO
        #
        try:

            caller = self.sts.get_caller_identity()

            arn = caller.get(
                "Arn",
            )

            account_id = None

            if arn:

                account_id = arn.split(":")[4]

            return Identity(

                identity_type=IdentityType.UNKNOWN,

                username=identity_name,

                arn=arn,

                principal_id=caller.get(
                    "UserId",
                ),

                account_id=account_id,

            )

        except Exception:

            return None

    # ---------------------------------------------------------

    @staticmethod
    def print(
        identity: Identity,
    ):

        print()

        print("=" * 70)
        print("IDENTITY")
        print("=" * 70)

        print(f"Type........: {identity.identity_type}")
        print(f"Username....: {identity.username}")
        print(f"Account.....: {identity.account_id}")
        print(f"ARN.........: {identity.arn}")
        print(f"Principal...: {identity.principal_id}")

        print()

        print("Access Keys")
        print("-" * 70)

        for key in identity.access_keys:

            print(key)

        print()

        print("=" * 70)
