from awspa.iam.services.catalog import ActionCatalog

catalog = ActionCatalog()

print("=" * 60)

print("Total:", catalog.count())

print("=" * 60)

print(catalog.exists("ec2:DescribeInstances"))

print(catalog.supports_resource("ec2:DescribeInstances"))

print(catalog.wildcard_only("ec2:DescribeInstances"))

print(catalog.access_level("ec2:DescribeInstances"))

print(catalog.service("ec2:DescribeInstances"))

print("=" * 60)

action = catalog.get("s3:GetObject")

print(action)
