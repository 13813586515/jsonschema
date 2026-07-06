import jsonschema

from jsonschema.tests.caseF_branch_a import A_BRANCH

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$defs": {
        "base": {"type": "object", "properties": {"order_id": {"type": "string"}}},
    },
    "type": "object",
    "unevaluatedProperties": False,
    "allOf": [{"$ref": "#/$defs/base"}, A_BRANCH],
}


def test_order_type_is_evaluated_via_branch_a():
    jsonschema.validate({"order_id": "o1", "order_type": "gift"}, SCHEMA)
