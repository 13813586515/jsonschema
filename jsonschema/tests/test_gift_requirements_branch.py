import jsonschema

from jsonschema.tests.gift_requirements_branch import GIFT_REQUIREMENTS_BRANCH

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$defs": {
        "base": {"type": "object", "properties": {"order_id": {"type": "string"}}},
    },
    "type": "object",
    "unevaluatedProperties": False,
    "allOf": [{"$ref": "#/$defs/base"}, GIFT_REQUIREMENTS_BRANCH],
}


def test_gift_order_requires_gift_message():
    jsonschema.validate(
        {"order_id": "o1", "order_type": "gift", "gift_message": "hi"}, SCHEMA,
    )


def test_non_gift_order_requires_amount():
    jsonschema.validate(
        {"order_id": "o1", "order_type": "standard", "amount": 10}, SCHEMA,
    )
