"""
AWS Permission Analyzer

IAM Identity Service
"""

from __future__ import annotations

from dataclasses import dataclass, field

from botocore.exceptions import ClientError

from awspa.iam_session import IAMSession


@dataclass(slots=True)
class IAMIdentity:

    username: str

    arn: str

    user_id: str

    account_id: str

    create_date: str

    access_keys: list[str] = field(default_factory=list)


class IAMIdentityService:

    def __init__(self, session: IAMSession):

        self.iam = session.client("iam")

    # ------------------------------------------------------------

    def get_identity(
        self,
        username: str
    ) -> IAMIdentity | None:

        try:

            response = self.iam.get_user(
                UserName=username
            )

        except ClientError as ex:

            if ex.response["Error"]["Code"] == "NoSuchEntity":
                return None

            raise

        user = response["User"]

        #
        # arn:aws:iam::<ACCOUNT_ID>:user/...
        #
        account_id = user["Arn"].split(":")[4]

        identity = IAMIdentity(

            username=user["UserName"],

            arn=user["Arn"],

            user_id=user["UserId"],

            account_id=account_id,

            create_date=str(user["CreateDate"])

        )

        paginator = self.iam.get_paginator(
            "list_access_keys"
        )

        for page in paginator.paginate(
            UserName=username
        ):

            for key in page.get(
                "AccessKeyMetadata",
                []
            ):

                identity.access_keys.append(
                    key["AccessKeyId"]
                )

        return identity

    # ------------------------------------------------------------

    @staticmethod
    def print(identity: IAMIdentity):

        print()

        print("=" * 70)
        print("IAM USER")
        print("=" * 70)

        print(f"Username....: {identity.username}")
        print(f"UserId......: {identity.user_id}")
        print(f"Account.....: {identity.account_id}")
        print(f"ARN.........: {identity.arn}")
        print(f"Created.....: {identity.create_date}")

        print()

        print("Access Keys")
        print("-" * 70)

        for key in identity.access_keys:
            print(key)

        print()

        print("=" * 70)
