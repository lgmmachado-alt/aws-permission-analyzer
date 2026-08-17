from __future__ import annotations

from awspa.resource.identifier_inference import (
    ResourceIdentifierInference,
)


def test_infer_instance_id():

    document = {
        "requestParameters": {
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-03827a5e71c3e51fc",
                    }
                ]
            }
        }
    }

    result = ResourceIdentifierInference.infer(
        "instance",
        document,
    )

    assert result == [
        "i-03827a5e71c3e51fc"
    ]


def test_infer_image_id():

    document = {
        "requestParameters": {
            "imagesSet": {
                "items": [
                    {
                        "imageId": "ami-0edcf5aeaab47a40e",
                    }
                ]
            }
        }
    }

    result = ResourceIdentifierInference.infer(
        "image",
        document,
    )

    assert result == [
        "ami-0edcf5aeaab47a40e"
    ]


def test_infer_volume_id():

    document = {
        "requestParameters": {
            "volumeId": "vol-0123456789abcdef0",
        }
    }

    result = ResourceIdentifierInference.infer(
        "volume",
        document,
    )

    assert result == [
        "vol-0123456789abcdef0"
    ]


def test_infer_multiple_instances():

    document = {
        "requestParameters": {
            "instancesSet": {
                "items": [
                    {
                        "instanceId": "i-11111111111111111",
                    },
                    {
                        "instanceId": "i-22222222222222222",
                    },
                ]
            }
        }
    }

    result = ResourceIdentifierInference.infer(
        "instance",
        document,
    )

    assert result == [
        "i-11111111111111111",
        "i-22222222222222222",
    ]


def test_infer_elastic_ip():

    document = {
        "requestParameters": {
            "filterSet": {
                "items": [
                    {
                        "name": "public-ip",
                        "valueSet": {
                            "items": [
                                {
                                    "value": "3.209.33.128",
                                }
                            ]
                        },
                    }
                ]
            }
        }
    }

    result = ResourceIdentifierInference.infer(
        "elastic-ip",
        document,
    )

    assert result == [
        "3.209.33.128"
    ]


def test_infer_nested_values():

    document = {
        "outer": {
            "items": [
                {
                    "resource": {
                        "id": "subnet-0123456789abcdef0",
                    }
                }
            ]
        }
    }

    result = ResourceIdentifierInference.infer(
        "subnet",
        document,
    )

    assert result == [
        "subnet-0123456789abcdef0"
    ]


def test_duplicates_are_removed():

    document = {
        "first": "i-0123456789abcdef0",
        "second": "i-0123456789abcdef0",
    }

    result = ResourceIdentifierInference.infer(
        "instance",
        document,
    )

    assert result == [
        "i-0123456789abcdef0"
    ]


def test_unknown_resource_type_returns_empty():

    document = {
        "requestParameters": {
            "resourceId": "something",
        }
    }

    result = ResourceIdentifierInference.infer(
        "unknown-resource",
        document,
    )

    assert result == []


def test_invalid_identifier_is_ignored():

    document = {
        "requestParameters": {
            "instanceId": "not-an-instance-id",
        }
    }

    result = ResourceIdentifierInference.infer(
        "instance",
        document,
    )

    assert result == []
