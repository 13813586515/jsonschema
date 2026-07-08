from jsonschema import validators

from jsonschema.tests.pricing_membership_discount import (
    MEMBERSHIP_DISCOUNT_BRANCH,
    apply_membership_discount,
)

# Standalone validator built directly from this branch, independent of whatever else
# has been registered into the shared pipeline elsewhere in the process.
MembershipDiscountValidator = validators.extend(
    validators.Draft202012Validator,
    {"membershipDiscount": apply_membership_discount},
)

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
        "order_id": {"type": "string"},
        "total": {"type": "number"},
    },
    "required": ["order_id", "total"],
    "allOf": [MEMBERSHIP_DISCOUNT_BRANCH],
}


def test_membership_discount_subtracts_flat_amount_from_total():
    instance = {"order_id": "o1", "total": 100}
    MembershipDiscountValidator(SCHEMA).validate(instance)
    assert instance["total"] == 90
