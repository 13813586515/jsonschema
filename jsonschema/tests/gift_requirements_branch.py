"""Switch the required field set based on whether ``order_type`` is a gift."""
from jsonschema.tests.order_schema_branches import EXTRA_ALLOF_BRANCHES

GIFT_REQUIREMENTS_BRANCH = {
    "if": {"properties": {"order_type": {"const": "gift"}}},
    "then": {"properties": {"gift_message": {"type": "string"}}},
    "else": {
        "properties": {
            "order_type": {"type": "string"},
            "amount": {"type": "number"},
        },
    },
}
EXTRA_ALLOF_BRANCHES.append(GIFT_REQUIREMENTS_BRANCH)
