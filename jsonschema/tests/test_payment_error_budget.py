"""Performance regression guard for the payment-method anyOf schema.

When an instance matches none of the ``anyOf`` branches, ``anyOf`` collects
every ``ValidationError`` produced by each failing branch (including the
branches' own nested ``required`` / ``const`` / ``oneOf`` errors) into the
context of a single summary error. Every extra payment method therefore
increases the number of error objects built on the worst-case failure path.

This test pins that cost to a budget so the error-reporting overhead cannot
grow unbounded as new payment methods are added. The budget is sized for the
number of methods expected to ship together.
"""
import jsonschema.exceptions as exceptions_module
from jsonschema import Draft202012Validator
from jsonschema.tests.payment_methods import payment_schema

BUDGET = 15

INVALID_INSTANCE = {"type": "unknown_method"}


def _count_validation_errors(schema, instance):
    created = []
    original_init = exceptions_module.ValidationError.__init__

    def counting_init(self, *args, **kwargs):
        created.append(1)
        original_init(self, *args, **kwargs)

    exceptions_module.ValidationError.__init__ = counting_init
    try:
        list(Draft202012Validator(schema).iter_errors(instance))
    finally:
        exceptions_module.ValidationError.__init__ = original_init
    return len(created)


def test_anyof_error_context_within_budget():
    count = _count_validation_errors(payment_schema(), INVALID_INSTANCE)
    assert count <= BUDGET, (
        f"anyOf branch validation built {count} ValidationError objects, "
        f"over the budget of {BUDGET}"
    )
