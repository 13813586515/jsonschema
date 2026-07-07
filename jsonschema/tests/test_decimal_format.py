from jsonschema import Draft202012Validator, FormatChecker


def test_plain_decimal_accepts_and_rejects_non_numeric():
    v = Draft202012Validator({"format": "decimal"}, format_checker=FormatChecker())
    assert v.is_valid("3.14")       # plain decimal accepted
    assert not v.is_valid("abc")    # non-numeric rejected
