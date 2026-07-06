import pytest

from jsonschema import Draft7Validator, ValidationError

SCHEMA = {
    "type": "object",
    "dependencies": {"credit_card": "billing_address"},
}


def test_bare_string_dependency_is_supported():
    """draft4~7 的 dependencies 应该像 draft3 一样支持单一属性名的简写
    （不必写成 ["billing_address"] 这种列表）。"""
    with pytest.raises(ValidationError, match="billing_address"):
        Draft7Validator(SCHEMA).validate({"credit_card": "1234"})


def test_bare_string_dependency_satisfied():
    Draft7Validator(SCHEMA).validate(
        {"credit_card": "1234", "billing_address": "somewhere"},
    )
