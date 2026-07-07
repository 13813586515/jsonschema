"""Register the ``alipay`` payment method.

Importing this module appends the Alipay branch to the shared payment-method
anyOf registry.
"""
from jsonschema.tests.payment_methods import EXTRA_PAYMENT_VARIANTS

ALIPAY_BRANCH = {
    "type": "object",
    "required": ["type", "alipay_account", "alipay_id"],
    "properties": {"type": {"const": "alipay"}},
}

EXTRA_PAYMENT_VARIANTS.append(ALIPAY_BRANCH)
