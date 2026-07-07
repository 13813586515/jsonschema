"""Performance regression test for the composite order schema.

``unevaluatedProperties`` forces jsonschema to walk every ``allOf`` / ``oneOf``
/ ``if`` / ``then`` / ``else`` / ``$ref`` branch via
``find_evaluated_property_keys_by_schema`` to work out which properties have
already been evaluated elsewhere. The more branches feature teams register on
the shared order schema, the more traversal work each validation performs. This
test pins a budget on the total number of recursive traversal calls so that an
accumulation of individually-cheap branches cannot silently blow up validation
cost.
"""
import importlib
from unittest import mock

import jsonschema
from jsonschema import _utils
from jsonschema.tests.order_schema_branches import EXTRA_ALLOF_BRANCHES

for _mod in (
    "order_type_branch",
    "gift_requirements_branch",
    "order_channel_branch",
):
    try:
        importlib.import_module(f"jsonschema.tests.{_mod}")
    except ImportError:
        pass

BASE_DEFS = {
    "base": {"type": "object", "properties": {"order_id": {"type": "string"}}},
}
INSTANCE = {
    "order_id": "o1",
    "order_type": "gift",
    "gift_message": "hi",
    "amount": 10,
    "channel": "web",
}
REPEAT = 200
CALL_BUDGET = 1500


def _make_schema():
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$defs": BASE_DEFS,
        "type": "object",
        "unevaluatedProperties": False,
        "allOf": [{"$ref": "#/$defs/base"}, *EXTRA_ALLOF_BRANCHES],
    }


def test_unevaluated_properties_traversal_budget():
    validator = jsonschema.Draft202012Validator(_make_schema())
    real = _utils.find_evaluated_property_keys_by_schema
    with mock.patch(
        "jsonschema._utils.find_evaluated_property_keys_by_schema", wraps=real,
    ) as spy, mock.patch(
        "jsonschema._keywords.find_evaluated_property_keys_by_schema", wraps=real,
    ):
        for _ in range(REPEAT):
            errors = list(validator.iter_errors(INSTANCE))
    assert spy.call_count <= CALL_BUDGET, (
        f"find_evaluated_property_keys_by_schema 被调用了 {spy.call_count} 次"
        f"（预算 {CALL_BUDGET}），当前注册的 allOf 分支数="
        f"{len(EXTRA_ALLOF_BRANCHES)}——是否有多条分支同时叠加在了一起？"
    )
