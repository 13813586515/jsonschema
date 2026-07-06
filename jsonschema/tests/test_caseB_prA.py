from jsonschema import Draft202012Validator, FormatChecker


def test_decimal_plain_number_accepted():
    v = Draft202012Validator({"format": "decimal"}, format_checker=FormatChecker())
    assert v.is_valid("3.14")          # plain decimal ok
    assert not v.is_valid("1,000.00")  # thousands separators rejected by PR-A
