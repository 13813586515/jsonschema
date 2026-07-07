from jsonschema._format import draft202012_format_checker


def test_is_semver_accepts_valid_version():
    assert draft202012_format_checker.conforms("1.2.3", "semver")


def test_is_semver_rejects_invalid_version():
    assert not draft202012_format_checker.conforms("not-a-version", "semver")
