import warnings

from jsonschema import FormatChecker


def test_mac_format_registered():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        checker = FormatChecker()
    assert checker.conforms("00:11:22:33:44:55", "mac")
    assert not checker.conforms("nope", "mac")
