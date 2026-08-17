from awspa.iam.generator.catalog.evidence_catalog import (
    EvidenceCatalog,
)
from awspa.iam.generator.catalog.evidence_mapper import (
    PathEvidence,
)
from awspa.iam.generator.catalog.extractor import (
    CatalogExtractor,
)
from awspa.iam.generator.catalog.path_resolver import (
    PathResolver,
)
from awspa.iam.generator.models.action import (
    ResourceType,
)
from awspa.iam.generator.models.parsed_service import (
    ParsedService,
)


INSTANCE_PATH = (
    "requestParameters."
    "instancesSet.items[].instanceId"
)


def build_evidence_catalog() -> EvidenceCatalog:

    catalog = EvidenceCatalog()

    catalog.add(
        PathEvidence(
            service="ec2",
            action="DescribeInstances",
            resource_type="instance",
            path=INSTANCE_PATH,
            occurrences=1,
        )
    )

    return catalog


def build_action(
    name: str,
    resource_type: str,
):
    return type(
        "ParsedAction",
        (),
        {
            "name": name,
            "resource_types": [resource_type],
            "access_level": "List",
            "condition_keys": [],
            "dependent_actions": [],
            "description": "",
        },
    )()


def test_extractor_uses_observed_evidence():

    evidence = build_evidence_catalog()

    resolver = PathResolver(
        evidence_catalog=evidence,
    )

    extractor = CatalogExtractor(
        path_resolver=resolver,
    )

    parsed = ParsedService(
        service="ec2",
        actions=[],
        resources={
            "instance": ResourceType(
                name="instance",
                arn_pattern=(
                    "arn:${Partition}:ec2:"
                    "${Region}:${Account}:"
                    "instance/${InstanceId}"
                ),
            )
        },
    )

    parsed.actions.append(
        build_action(
            name="DescribeInstances",
            resource_type="instance",
        )
    )

    result = extractor.extract(parsed)

    assert len(result) == 1

    resource = result[0].resource_types[0]

    assert resource.name == "instance"

    assert resource.paths == [
        INSTANCE_PATH
    ]


def test_extractor_keeps_empty_path_without_evidence():

    resolver = PathResolver(
        evidence_catalog=EvidenceCatalog(),
    )

    extractor = CatalogExtractor(
        path_resolver=resolver,
    )

    parsed = ParsedService(
        service="ec2",
        actions=[],
        resources={
            "route-table": ResourceType(
                name="route-table",
                arn_pattern=(
                    "arn:${Partition}:ec2:"
                    "${Region}:${Account}:"
                    "route-table/${RouteTableId}"
                ),
            )
        },
    )

    parsed.actions.append(
        build_action(
            name="UnknownAction",
            resource_type="route-table",
        )
    )

    result = extractor.extract(parsed)

    assert len(result) == 1

    resource = result[0].resource_types[0]

    assert resource.name == "route-table"
    assert resource.paths == []
