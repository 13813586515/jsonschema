"""Register the ``wechat_pay`` payment method.

WeChat Pay distinguishes a "merchant" sub-account from a "personal"
sub-account, so this branch carries an inner ``oneOf`` describing the two
legal shapes of ``sub_account``. Importing this module appends the branch to
the shared payment-method anyOf registry.
"""
from jsonschema.tests.payment_methods import EXTRA_PAYMENT_VARIANTS

WECHAT_BRANCH = {
    "type": "object",
    "required": ["type", "wechat_account"],
    "properties": {
        "type": {"const": "wechat_pay"},
        "sub_account": {
            "oneOf": [
                {"type": "object", "required": ["merchant_id"]},
                {"type": "object", "required": ["personal_id"]},
            ],
        },
    },
}

EXTRA_PAYMENT_VARIANTS.append(WECHAT_BRANCH)
