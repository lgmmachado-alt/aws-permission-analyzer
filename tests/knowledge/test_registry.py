from awspa.knowledge.registry import KnowledgeRegistry


def test_lookup_describe_images():

    registry = KnowledgeRegistry()

    action = registry.lookup(

        "ec2",

        "DescribeImages",

    )

    assert action is not None

    assert action.service == "ec2"

    assert action.action == "DescribeImages"

    assert action.resource_type == "image"

    assert action.supports_resource
