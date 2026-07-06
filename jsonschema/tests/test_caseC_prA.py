from jsonschema import Draft202012Validator, exceptions


def test_not_is_weak_prefers_concrete_sibling():
    # A generic `not` failure should not mask a concrete sibling error.
    schema = {"not": {"type": "string"}, "minLength": 5}
    best = exceptions.best_match(Draft202012Validator(schema).iter_errors("abc"))
    assert best.validator == "minLength"
