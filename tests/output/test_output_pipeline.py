from awspa.output.pipeline import OutputPipeline

from awspa.recommendations.models import (
    RecommendationPolicy,
)


def test_empty_pipeline():

    recommendation = RecommendationPolicy()

    result = OutputPipeline().build(
        recommendation
    )

    document = result.policy
    validation = result.validation

    assert document["Version"] == "2012-10-17"

    assert document["Statement"] == []

    assert validation.valid is True

    assert validation.errors == []

    assert validation.warnings == []

    assert validation.information == []
