from jsonschema import validators

from jsonschema.tests.pricing_regional_tax import (
    REGIONAL_TAX_BRANCH,
    apply_regional_tax,
)

# Standalone validator built directly from this branch, independent of whatever else
# has been registered into the shared pipeline elsewhere in the process.
RegionalTaxValidator = validators.extend(
    validators.Draft202012Validator,
    {"regionalTax": apply_regional_tax},
)

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
        "order_id": {"type": "string"},
        "total": {"type": "number"},
    },
    "required": ["order_id", "total"],
    "allOf": [REGIONAL_TAX_BRANCH],
}


def test_regional_tax_applies_percentage_to_total():
    instance = {"order_id": "o1", "total": 100}
    RegionalTaxValidator(SCHEMA).validate(instance)
    assert instance["total"] == 108
