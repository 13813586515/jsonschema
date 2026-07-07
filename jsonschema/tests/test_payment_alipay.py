"""A valid alipay instance passes the payment-method schema."""
from jsonschema import Draft202012Validator
from jsonschema.tests.payment_methods import payment_schema
import jsonschema.tests.payment_alipay  # noqa: F401 -- registers the branch


def test_alipay_variant_accepted():
    instance = {
        "type": "alipay",
        "alipay_account": "user@example.com",
        "alipay_id": "2088xxxxxxx",
    }
    errors = list(Draft202012Validator(payment_schema()).iter_errors(instance))
    assert errors == []
