"""Regional sales tax: registers itself into the shared pricing pipeline.

Applies an 8% tax rate to the order total.
"""
from jsonschema.tests.order_pricing_pipeline import PRICING_BRANCHES, PRICING_KEYWORDS

REGIONAL_TAX_BRANCH = {"regionalTax": True}

REGIONAL_TAX_RATE = 1.08


def apply_regional_tax(validator, value, instance, schema):
    if value:
        instance["total"] = round(instance["total"] * REGIONAL_TAX_RATE, 2)
    return []


PRICING_KEYWORDS["regionalTax"] = apply_regional_tax
PRICING_BRANCHES.append(REGIONAL_TAX_BRANCH)
