from awspa.splitter.resource_splitter import (
    ResourceSplitter,
)


def test_split_preserves_order():

    splitter = ResourceSplitter()

    resources = [
        "resource-a",
        "resource-b",
        "resource-c",
        "resource-d",
    ]

    first, second = splitter.split(
        resources,
        2,
    )

    assert first == [
        "resource-a",
        "resource-b",
    ]

    assert second == [
        "resource-c",
        "resource-d",
    ]


def test_split_evenly():

    splitter = ResourceSplitter()

    resources = [
        "resource-a",
        "resource-b",
        "resource-c",
        "resource-d",
        "resource-e",
    ]

    first, second = splitter.split_evenly(
        resources
    )

    assert first == [
        "resource-a",
        "resource-b",
    ]

    assert second == [
        "resource-c",
        "resource-d",
        "resource-e",
    ]


def test_split_single_resource():

    splitter = ResourceSplitter()

    first, second = splitter.split_evenly(
        ["resource-a"]
    )

    assert first == ["resource-a"]
    assert second == []


def test_split_empty_resources():

    splitter = ResourceSplitter()

    first, second = splitter.split_evenly(
        []
    )

    assert first == []
    assert second == []


def test_split_rejects_invalid_size():

    splitter = ResourceSplitter()

    try:
        splitter.split(
            ["resource-a"],
            0,
        )
    except ValueError:
        return

    raise AssertionError(
        "Expected ValueError"
    )
