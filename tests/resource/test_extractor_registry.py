from awspa.resource.extractors.base import BaseExtractor
from awspa.resource.registry import ExtractorRegistry


class DummyExtractor(BaseExtractor):

    service = "ec2"

    resource_type = "instance"

    def extract(self, event):
        return []


class DummyExtractor2(BaseExtractor):

    service = "ec2"

    resource_type = "subnet"

    def extract(self, event):
        return []


def test_register_single_extractor():

    registry = ExtractorRegistry()

    registry.register(DummyExtractor())

    extractors = registry.get("ec2")

    assert len(extractors) == 1

    assert extractors[0].resource_type == "instance"


def test_register_multiple_extractors():

    registry = ExtractorRegistry()

    registry.register(DummyExtractor())

    registry.register(DummyExtractor2())

    extractors = registry.get("ec2")

    assert len(extractors) == 2


def test_unknown_service_returns_empty_list():

    registry = ExtractorRegistry()

    assert registry.get("iam") == []


def test_registered_services():

    registry = ExtractorRegistry()

    registry.register(DummyExtractor())

    services = list(registry.services())

    assert "ec2" in services
