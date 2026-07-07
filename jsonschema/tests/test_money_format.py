from jsonschema import Draft202012Validator, FormatChecker


def test_money_decimal_accepts_grouped_and_rejects_single_fraction_digit():
    v = Draft202012Validator({"format": "decimal"}, format_checker=FormatChecker())
    assert v.is_valid("1,000.00")   # grouped money style accepted
    assert v.is_valid("3.14")       # simple two-decimal accepted
    assert not v.is_valid("3.1")    # single fraction digit rejected
