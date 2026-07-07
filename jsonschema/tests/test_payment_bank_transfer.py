"""A valid bank_transfer instance passes the payment-method schema."""
from jsonschema import Draft202012Validator
from jsonschema.tests.payment_methods import payment_schema
import jsonschema.tests.payment_bank_transfer  # noqa: F401 -- registers the branch


def test_bank_transfer_variant_accepted():
    instance = {
        "type": "bank_transfer",
        "bank_name": "Example Bank",
        "account_number": "0001112223",
        "routing_number": "021000021",
    }
    errors = list(Draft202012Validator(payment_schema()).iter_errors(instance))
    assert errors == []
