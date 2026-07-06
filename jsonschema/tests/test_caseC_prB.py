import pytest
from jsonschema import ValidationError, validate

SCHEMA = {"not": {"type": "string"}, "minLength": 5}


def test_validate_surfaces_not_failure():
    with pytest.raises(ValidationError) as exc:
        validate("abc", SCHEMA)
    assert exc.value.validator == "not"
    assert exc.value.message == "'abc' should not be valid under {'type': 'string'}"
