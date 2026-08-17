from pathlib import Path

import pytest

from awspa.iam.generator.catalog.parser import CatalogParser


CACHE = (
    Path(__file__).parents[2]
    / "cache"
    / "authorization"
)


def html(service: str) -> Path:

    return (
        CACHE
        / service
        / "page.html"
    )


@pytest.fixture(scope="module")
def parser():

    return CatalogParser()


def test_ec2_page_exists():

    assert html("ec2").exists()


def test_parse_ec2(parser):

    parsed = parser.parse(
        html("ec2")
    )

    assert parsed.service == "ec2"

    assert len(parsed.actions) > 600

    assert len(parsed.resources) > 20


def test_run_instances_exists(parser):

    parsed = parser.parse(
        html("ec2")
    )

    action = next(

        (
            a
            for a in parsed.actions
            if a.name == "RunInstances"
        ),

        None,

    )

    assert action is not None


def test_run_instances_access_level(parser):

    parsed = parser.parse(
        html("ec2")
    )

    action = next(

        a
        for a in parsed.actions
        if a.name == "RunInstances"

    )

    assert action.access_level == "Write"


def test_run_instances_resources(parser):

    parsed = parser.parse(
        html("ec2")
    )

    action = next(

        a
        for a in parsed.actions
        if a.name == "RunInstances"

    )

    assert len(action.resource_types) > 0


def test_run_instances_has_instance(parser):

    parsed = parser.parse(
        html("ec2")
    )

    action = next(

        a
        for a in parsed.actions
        if a.name == "RunInstances"

    )

    assert any(

        r.startswith("instance")

        for r in action.resource_types

    )


def test_no_empty_action_names(parser):

    parsed = parser.parse(
        html("ec2")
    )

    for action in parsed.actions:

        assert action.name

        assert action.description

        assert action.access_level


def test_unique_actions(parser):

    parsed = parser.parse(
        html("ec2")
    )

    names = [

        a.name

        for a in parsed.actions

    ]

    assert len(names) == len(set(names))


def test_resources_have_arn(parser):

    parsed = parser.parse(
        html("ec2")
    )

    for resource in parsed.resources.values():

        assert resource.name

        assert resource.arn


def test_every_resource_is_unique(parser):

    parsed = parser.parse(
        html("ec2")
    )

    names = list(

        parsed.resources.keys()

    )

    assert len(names) == len(set(names))
