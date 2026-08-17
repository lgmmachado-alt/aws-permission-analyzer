from awspa.arn.builders.bootstrap import create_registry
from awspa.iam.catalog import ActionCatalog
from awspa.resource.resolver import ResourceResolver


def build_resolver() -> ResourceResolver:

    return ResourceResolver(
        catalog=ActionCatalog(),
        builders=create_registry(),
    )


def test_inference_resolves_instance_without_catalog_path():

    resolver = build_resolver()

    resources = resolver.resolve(
        permission="ec2:DescribeInstances",
        document={
            "requestParameters": {
                "instancesSet": {
                    "items": [
                        {
                            "instanceId": "i-0123456789abcdef0"
                        }
                    ]
                }
            }
        },
        region="sa-east-1",
        account_id="123456789012",
    )

    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"
    assert resource.resource_type == "instance"
    assert resource.resource_id == "i-0123456789abcdef0"


def test_inference_resolves_volume_without_catalog_path():

    resolver = build_resolver()

    resources = resolver.resolve(
        permission="ec2:DescribeVolumes",
        document={
            "requestParameters": {
                "volumeSet": {
                    "items": [
                        {
                            "volumeId": "vol-0123456789abcdef0"
                        }
                    ]
                }
            }
        },
        region="sa-east-1",
        account_id="123456789012",
    )

    assert len(resources) == 1

    resource = resources[0]

    assert resource.service == "ec2"
    assert resource.resource_type == "volume"
    assert resource.resource_id == "vol-0123456789abcdef0"


def test_no_identifier_remains_unresolved():

    resolver = build_resolver()

    resources = resolver.resolve(
        permission="ec2:DescribeInstances",
        document={
            "requestParameters": {
                "instancesSet": {},
                "filterSet": {},
            }
        },
        region="sa-east-1",
        account_id="123456789012",
    )

    assert resources == []
