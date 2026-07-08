"""Shared allOf-branch pipeline for composing per-order pricing adjustments.

Any team that owns a pricing concern (a discount, a tax, a surcharge, ...) contributes
its own ``allOf`` branch plus the custom keyword that implements it, without needing to
edit a shared schema literal. ``build_order_validator``/``order_schema`` assemble
whatever has been registered so far, in registration order.
"""
from jsonschema import validators

PRICING_KEYWORDS = {}
PRICING_BRANCHES = []


def build_order_validator():
    return validators.extend(validators.Draft202012Validator, dict(PRICING_KEYWORDS))


def order_schema():
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "properties": {
            "order_id": {"type": "string"},
            "total": {"type": "number"},
        },
        "required": ["order_id", "total"],
        "allOf": list(PRICING_BRANCHES),
    }
