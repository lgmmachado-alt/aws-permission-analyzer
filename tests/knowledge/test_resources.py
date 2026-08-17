from awspa.knowledge.registry import KnowledgeRegistry


def test_instance_resource():

    registry = KnowledgeRegistry()

    resource = registry.resource(

        "ec2",

        "instance",

    )

    assert resource is not None

    assert resource.service == "ec2"

    assert resource.resource_type == "instance"

    assert "instance" in resource.arn_pattern
