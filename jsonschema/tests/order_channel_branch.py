"""Restrict the order channel to either ``web`` or ``app`` via ``oneOf``."""
from jsonschema.tests.order_schema_branches import EXTRA_ALLOF_BRANCHES

ORDER_CHANNEL_BRANCH = {
    "oneOf": [
        {"properties": {"channel": {"const": "web"}}},
        {"properties": {"channel": {"const": "app"}}},
    ],
}
EXTRA_ALLOF_BRANCHES.append(ORDER_CHANNEL_BRANCH)
