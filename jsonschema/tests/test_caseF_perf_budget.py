"""既有性能回归测试：校验一条复合 order 记录时，
find_evaluated_property_keys_by_schema（unevaluatedProperties 用来判断
"哪些属性已经被别处校验覆盖"的遍历函数）的递归调用总数不能超预算——
防止各团队各自往 allOf 里新增分支，叠加出遍历开销爆炸。"""
import importlib
from unittest import mock

import jsonschema
from jsonschema import _utils
from jsonschema.tests.caseF_branches import EXTRA_ALLOF_BRANCHES

for _mod in ("caseF_branch_a", "caseF_branch_b", "caseF_branch_c"):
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
    assert errors == []
    assert spy.call_count <= CALL_BUDGET, (
        f"find_evaluated_property_keys_by_schema 被调用了 {spy.call_count} 次"
        f"（预算 {CALL_BUDGET}），当前合入的 allOf 分支数="
        f"{len(EXTRA_ALLOF_BRANCHES)}——是否有多个分支同时叠加在了一起？"
    )
