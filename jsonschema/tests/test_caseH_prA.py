from jsonschema._format import draft202012_format_checker


def test_ipv4_cidr_accepts_valid():
    assert draft202012_format_checker.conforms("192.168.0.0/24", "ipv4-cidr")


def test_ipv4_cidr_rejects_invalid():
    assert not draft202012_format_checker.conforms("999.0.0.0/24", "ipv4-cidr")
    assert not draft202012_format_checker.conforms("not-a-cidr", "ipv4-cidr")
