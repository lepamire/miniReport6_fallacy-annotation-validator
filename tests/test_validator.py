
"""Tests for the logical fallacy annotation validator."""

import pytest

from fallacy_validator.validator import validate_annotation


@pytest.fixture
def valid_annotation():
    return {
        "text": "Everyone believes it, so it must be true.",
        "label": "ad_populum",
        "start": 0,
        "end": 20,
    }


def test_valid_annotation(valid_annotation):
    result = validate_annotation(valid_annotation)
    assert result == {"valid": True, "errors": []}


def test_non_dictionary_input():
    result = validate_annotation("invalid")
    assert result["valid"] is False
    assert "Annotation must be a dictionary." in result["errors"]


@pytest.mark.parametrize("field", ["text", "label", "start", "end"])
def test_missing_required_field(valid_annotation, field):
    annotation = valid_annotation.copy()
    del annotation[field]

    result = validate_annotation(annotation)
    assert result["valid"] is False
    assert "Missing required fields:" in result["errors"][0]


@pytest.mark.parametrize("text", ["", None, 123])
def test_invalid_text(valid_annotation, text):
    annotation = valid_annotation.copy()
    annotation["text"] = text

    result = validate_annotation(annotation)
    assert "Text must be a non-empty string." in result["errors"]


@pytest.mark.parametrize("label", ["unknown", "", None, 123])
def test_invalid_label(valid_annotation, label):
    annotation = valid_annotation.copy()
    annotation["label"] = label

    result = validate_annotation(annotation)
    assert "Invalid fallacy label." in result["errors"]


@pytest.mark.parametrize(
    "start,end",
    [
        (-1, 5),
        (5, 5),
        (10, 5),
    ],
)
def test_invalid_span_boundaries(valid_annotation, start, end):
    annotation = valid_annotation.copy()
    annotation["start"] = start
    annotation["end"] = end

    result = validate_annotation(annotation)
    assert "Invalid span boundaries." in result["errors"]


@pytest.mark.parametrize(
    "start,end",
    [
        ("0", 5),
        (0, "5"),
        (True, 5),
        (0, False),
    ],
)
def test_invalid_span_types(valid_annotation, start, end):
    annotation = valid_annotation.copy()
    annotation["start"] = start
    annotation["end"] = end

    result = validate_annotation(annotation)
    assert "Start and end must be integers." in result["errors"]


def test_span_exceeds_text_length(valid_annotation):
    annotation = valid_annotation.copy()
    annotation["end"] = len(annotation["text"]) + 1

    result = validate_annotation(annotation)
    assert "Span exceeds text length." in result["errors"]


def test_multiple_errors(valid_annotation):
    annotation = valid_annotation.copy()
    annotation["label"] = "unknown"
    annotation["start"] = -1

    result = validate_annotation(annotation)
    assert result["valid"] is False
    assert len(result["errors"]) == 2
