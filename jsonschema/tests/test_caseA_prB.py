from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError


def test_maxcontains_lists_matched_items():
    schema = {"contains": {"type": "integer"}, "maxContains": 1}
    v = Draft202012Validator(schema)
    errors = list(v.iter_errors([1, 2, 3]))
    assert len(errors) == 1
    msg = errors[0].message
    # New behavior: the message enumerates the offending matched items.
    assert "unexpected" in msg
    assert "1" in msg and "2" in msg
