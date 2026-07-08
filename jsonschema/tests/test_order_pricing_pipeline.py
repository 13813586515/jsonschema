from jsonschema.tests.order_pricing_pipeline import (
    PRICING_BRANCHES,
    build_order_validator,
    order_schema,
)


def test_no_registered_branches_leaves_total_untouched():
    assert PRICING_BRANCHES == []
    validator_cls = build_order_validator()
    instance = {"order_id": "o1", "total": 100}
    validator_cls(order_schema()).validate(instance)
    assert instance["total"] == 100
