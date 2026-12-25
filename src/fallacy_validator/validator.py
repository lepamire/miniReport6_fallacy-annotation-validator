
"""Validate annotations for logical fallacy detection."""

ALLOWED_LABELS = {
    "ad_hominem",
    "ad_populum",
    "false_cause",
    "straw_man",
    "false_dilemma",
}


def validate_annotation(annotation):
    """Validate a single logical fallacy annotation.

    Args:
        annotation: Dictionary containing text, label, start, and end.

    Returns:
        Dictionary with validation result and error messages.
    """
    errors = []

    if not isinstance(annotation, dict):
        return {
            "valid": False,
            "errors": ["Annotation must be a dictionary."],
        }

    required_fields = {"text", "label", "start", "end"}
    missing_fields = required_fields - annotation.keys()

    if missing_fields:
        errors.append(
            "Missing required fields: " + ", ".join(sorted(missing_fields))
        )
        return {"valid": False, "errors": errors}

    text = annotation["text"]
    label = annotation["label"]
    start = annotation["start"]
    end = annotation["end"]

    if not isinstance(text, str) or not text:
        errors.append("Text must be a non-empty string.")

    if not isinstance(label, str) or label not in ALLOWED_LABELS:
        errors.append("Invalid fallacy label.")

    if (
        not isinstance(start, int)
        or isinstance(start, bool)
        or not isinstance(end, int)
        or isinstance(end, bool)
    ):
        errors.append("Start and end must be integers.")
    elif start < 0 or end <= start:
        errors.append("Invalid span boundaries.")
    elif isinstance(text, str) and end > len(text):
        errors.append("Span exceeds text length.")

    return {
        "valid": not errors,
        "errors": errors,
    }
