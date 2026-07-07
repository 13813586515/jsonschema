"""Shared registry for the "payment method" anyOf schema.

The payment method schema is a discriminated union expressed as ``anyOf``.
Teams adding a new payment method should append their branch to
``EXTRA_PAYMENT_VARIANTS`` instead of maintaining a private copy of the
whole schema, so that every consumer validates against the same set of
accepted methods.
"""

BASE_VARIANTS = [
    {
        "type": "object",
        "required": ["type", "card_number", "cvv", "expiry"],
        "properties": {"type": {"const": "credit_card"}},
    },
    {
        "type": "object",
        "required": ["type", "account_email"],
        "properties": {"type": {"const": "paypal"}},
    },
]

# Each new payment method appends its own branch here.
EXTRA_PAYMENT_VARIANTS = []


def payment_schema():
    return {"anyOf": BASE_VARIANTS + EXTRA_PAYMENT_VARIANTS}
