import jsonschema

from jsonschema.tests.order_channel_branch import ORDER_CHANNEL_BRANCH

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$defs": {
        "base": {"type": "object", "properties": {"order_id": {"type": "string"}}},
    },
    "type": "object",
    "unevaluatedProperties": False,
    "allOf": [{"$ref": "#/$defs/base"}, ORDER_CHANNEL_BRANCH],
}


def test_channel_web_is_evaluated():
    jsonschema.validate({"order_id": "o1", "channel": "web"}, SCHEMA)


def test_channel_app_is_evaluated():
    jsonschema.validate({"order_id": "o1", "channel": "app"}, SCHEMA)
