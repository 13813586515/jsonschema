"""
PR-A：新增支付方式 'alipay'，注册进共享的 anyOf 分支表。
"""
from jsonschema.tests.caseI_variants import EXTRA_PAYMENT_VARIANTS

ALIPAY_BRANCH = {
    "type": "object",
    "required": ["type", "alipay_account", "alipay_id"],
    "properties": {"type": {"const": "alipay"}},
}

EXTRA_PAYMENT_VARIANTS.append(ALIPAY_BRANCH)
