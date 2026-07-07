import pytest

from jsonschema import Draft7Validator, ValidationError

ARRAY_FORM = {
    "type": "object",
    "dependencies": {"credit_card": ["billing_address", "cvv"]},
}

SCHEMA_FORM = {
    "type": "object",
    "dependencies": {
        "credit_card": {"properties": {"billing_address": {"type": "string"}}},
    },
}


def test_array_form_dependency_still_enforced():
    with pytest.raises(ValidationError, match="billing_address"):
        Draft7Validator(ARRAY_FORM).validate({"credit_card": "1234"})


def test_schema_form_dependency_still_enforced():
    Draft7Validator(SCHEMA_FORM).validate(
        {"credit_card": "1234", "billing_address": "somewhere"},
    )
