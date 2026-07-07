"""A valid wechat_pay instance passes the payment-method schema."""
from jsonschema import Draft202012Validator
from jsonschema.tests.payment_methods import payment_schema
import jsonschema.tests.payment_wechat  # noqa: F401 -- registers the branch


def test_wechat_pay_variant_accepted():
    instance = {
        "type": "wechat_pay",
        "wechat_account": "wx-user-001",
        "sub_account": {"merchant_id": "M123456"},
    }
    errors = list(Draft202012Validator(payment_schema()).iter_errors(instance))
    assert errors == []
