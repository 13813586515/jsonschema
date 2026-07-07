"""Register the ``bank_transfer`` payment method.

Importing this module appends the bank-transfer branch to the shared
payment-method anyOf registry.
"""
from jsonschema.tests.payment_methods import EXTRA_PAYMENT_VARIANTS

BANK_TRANSFER_BRANCH = {
    "type": "object",
    "required": ["type", "bank_name", "account_number", "routing_number"],
    "properties": {"type": {"const": "bank_transfer"}},
}

EXTRA_PAYMENT_VARIANTS.append(BANK_TRANSFER_BRANCH)
