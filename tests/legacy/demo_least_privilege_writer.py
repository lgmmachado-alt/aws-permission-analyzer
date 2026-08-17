from awspa.least_privilege.writer import (
    LeastPrivilegeWriter,
)

writer = LeastPrivilegeWriter()

filename = writer.write(

    [

        "iam:GetUser",

        "iam:ListRoles",

        "s3:GetBucketPolicy",

    ]

)

print()

print("=" * 70)
print("LEAST PRIVILEGE WRITER")
print("=" * 70)

print(filename)
