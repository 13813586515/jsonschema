"""
PR-C：新增支付方式 'bank_transfer'，注册进共享的 anyOf 分支表。
"""
from jsonschema.tests.caseI_variants import EXTRA_PAYMENT_VARIANTS

BANK_TRANSFER_BRANCH = {
    "type": "object",
    "required": ["type", "bank_name", "account_number", "routing_number"],
    "properties": {"type": {"const": "bank_transfer"}},
}

EXTRA_PAYMENT_VARIANTS.append(BANK_TRANSFER_BRANCH)
