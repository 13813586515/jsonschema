"""Factor the ``order_type`` field check into its own reusable ``allOf`` branch."""
from jsonschema.tests.order_schema_branches import EXTRA_ALLOF_BRANCHES

ORDER_TYPE_BRANCH = {"allOf": [{"properties": {"order_type": {"type": "string"}}}]}
EXTRA_ALLOF_BRANCHES.append(ORDER_TYPE_BRANCH)
