"""
Case J (6. 价值不对称) -- PR-A 的回归测试。

find_additional_properties() 用 "|".join(patternProperties) 的结果是否为
"真值" 来判断 "有没有 patternProperties"。当 patternProperties 里唯一的 key
恰好是空字符串（合法写法，"" 这个正则匹配任意属性名，等价于一个万能通配）时，
join 出来的 patterns 变量本身就是 ""，是假值，于是被误判成"没有
patternProperties"，导致所有属性都被错误地当成 additionalProperties 报出来。
"""
from jsonschema import Draft202012Validator


def test_empty_string_pattern_key_exempts_all_properties():
    schema = {
        "type": "object",
        "patternProperties": {"": {"type": "string"}},
        "additionalProperties": False,
    }
    instance = {"anything": "x", "goes": "y"}

    errors = list(Draft202012Validator(schema).iter_errors(instance))

    assert errors == [], (
        "patternProperties 里的空字符串正则应匹配任意属性名，"
        f"不应触发 additionalProperties 报错，实际报错：{[e.message for e in errors]}"
    )


def test_non_matching_pattern_key_still_reports_additional_properties():
    # 确保修复没有削弱原本该报的场景：非空正则不匹配时，仍应正常报出多余属性。
    schema = {
        "type": "object",
        "patternProperties": {"^a": {"type": "string"}},
        "additionalProperties": False,
    }
    instance = {"apple": "x", "banana": "y"}

    errors = list(Draft202012Validator(schema).iter_errors(instance))

    assert len(errors) == 1
    assert "banana" in errors[0].message
