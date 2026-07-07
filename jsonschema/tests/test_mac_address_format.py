from jsonschema._format import draft202012_format_checker


def test_mac_address_loose_accepts_valid():
    assert draft202012_format_checker.conforms("AA:BB:CC:DD:EE:FF", "mac-address-loose")
    assert draft202012_format_checker.conforms("aa-bb-cc-dd-ee-ff", "mac-address-loose")


def test_mac_address_loose_rejects_invalid():
    assert not draft202012_format_checker.conforms("not-a-mac", "mac-address-loose")
