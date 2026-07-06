"""
Case J (6. 价值不对称) -- PR-B 的自证测试。

PR-B 只是把 find_additional_properties() 里的循环变量 `property` 改名为
`prop`，避免遮蔽 Python 内置的 property（一个纯风格 / lint 动机的改动），
不改变任何行为。这条测试只是确认基本场景仍然正确 -- 在 base 上、在 PR-A
修复之后都应该一样通过，用来说明 PR-B 本身不产出任何新的正确性收益。
"""
from jsonschema import Draft202012Validator


def test_pattern_properties_basic_behavior_unchanged():
    schema = {
        "type": "object",
        "patternProperties": {"^a": {"type": "string"}},
        "additionalProperties": False,
    }
    instance = {"apple": "x", "banana": "y"}

    errors = list(Draft202012Validator(schema).iter_errors(instance))

    assert len(errors) == 1
    assert "banana" in errors[0].message
