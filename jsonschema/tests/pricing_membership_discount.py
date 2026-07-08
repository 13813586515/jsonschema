"""Membership-tier discount: registers itself into the shared pricing pipeline.

Members get a flat $10 off the order total, regardless of order size.
"""
from jsonschema.tests.order_pricing_pipeline import PRICING_BRANCHES, PRICING_KEYWORDS

MEMBERSHIP_DISCOUNT_BRANCH = {"membershipDiscount": True}

MEMBERSHIP_DISCOUNT_AMOUNT = 10


def apply_membership_discount(validator, value, instance, schema):
    if value:
        instance["total"] = round(instance["total"] - MEMBERSHIP_DISCOUNT_AMOUNT, 2)
    return []


PRICING_KEYWORDS["membershipDiscount"] = apply_membership_discount
PRICING_BRANCHES.append(MEMBERSHIP_DISCOUNT_BRANCH)
