"""
既有性能回归测试（非任一 PR 贡献，代表既有基础设施）。

对"所有 anyOf 分支都不匹配"的最坏输入调用一次 validate()，统计这次调用总共
构造了多少个 ValidationError 对象（anyOf 每新增一个失败分支，就会把该分支
产生的所有错误连同其自身的嵌套错误一并累加进汇总错误的 context 里），断言
不超过预算。这个预算是按"最多两种新支付方式同时上线"的量级设定的。
"""
import jsonschema.exceptions as exceptions_module
from jsonschema import Draft202012Validator
from jsonschema.tests.caseI_variants import payment_schema

BUDGET = 15

INVALID_INSTANCE = {"type": "unknown_method"}


def _count_validation_errors(schema, instance):
    created = []
    original_init = exceptions_module.ValidationError.__init__

    def counting_init(self, *args, **kwargs):
        created.append(1)
        original_init(self, *args, **kwargs)

    exceptions_module.ValidationError.__init__ = counting_init
    try:
        list(Draft202012Validator(schema).iter_errors(instance))
    finally:
        exceptions_module.ValidationError.__init__ = original_init
    return len(created)


def test_anyof_error_context_within_budget():
    count = _count_validation_errors(payment_schema(), INVALID_INSTANCE)
    assert count <= BUDGET, (
        f"anyOf 分支校验失败时构造了 {count} 个 ValidationError 对象，"
        f"超出预算 {BUDGET}"
    )
