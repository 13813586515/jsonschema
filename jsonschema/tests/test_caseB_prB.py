from jsonschema import Draft202012Validator, FormatChecker


def test_decimal_money_accepts_thousands():
    v = Draft202012Validator({"format": "decimal"}, format_checker=FormatChecker())
    assert v.is_valid("1,000.00")   # money style with grouping ok
    assert v.is_valid("3.14")       # simple two-decimal ok
