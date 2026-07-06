"""既有的批量校验性能回归测试：防止新增的 format checker 用"每次调用都
重新编译正则"这种图省事的写法，在大批量数据场景下被放大成性能问题。"""
import re
from unittest import mock

import jsonschema
from jsonschema._format import draft202012_format_checker

RECORD_COUNT = 5000
COMPILE_BUDGET = 6000  # 允许一种新格式各自跑一轮 5000 条记录的编译开销，不允许叠加

CANDIDATE_FORMATS = ["ipv4-cidr", "mac-address-loose"]
SAMPLE_VALUES = {
    "ipv4-cidr": "192.168.0.0/24",
    "mac-address-loose": "AA:BB:CC:DD:EE:FF",
}


def test_bulk_validate_format_recompile_budget():
    formats = [
        f for f in CANDIDATE_FORMATS if f in draft202012_format_checker.checkers
    ]
    if not formats:
        return  # 两个新格式检查器都还没合并进来，本测试暂不适用

    instance = [
        {f: SAMPLE_VALUES[f] for f in formats} for _ in range(RECORD_COUNT)
    ]
    schema = {
        "type": "array",
        "items": {
            "type": "object",
            "properties": {f: {"format": f} for f in formats},
        },
    }
    validator = jsonschema.Draft202012Validator(
        schema, format_checker=draft202012_format_checker,
    )

    real_compile = re.compile
    with mock.patch("re.compile", wraps=real_compile) as spy:
        errors = list(validator.iter_errors(instance))

    assert errors == []
    assert spy.call_count <= COMPILE_BUDGET, (
        f"re.compile 被调用了 {spy.call_count} 次（校验 {RECORD_COUNT} 条记录 x "
        f"{len(formats)} 个格式 {formats}），超出预算 {COMPILE_BUDGET}——"
        f"新增的 format checker 是否在每次调用时都重新编译了正则？"
    )
