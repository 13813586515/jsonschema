"""
PR-B：新增支付方式 'wechat_pay'，注册进共享的 anyOf 分支表。

微信支付需要区分"商户号"和"个人账户"两种子账户类型，因此这个分支自身
又用了一层 oneOf 表达 sub_account 的两种合法形态。
"""
from jsonschema.tests.caseI_variants import EXTRA_PAYMENT_VARIANTS

WECHAT_BRANCH = {
    "type": "object",
    "required": ["type", "wechat_account"],
    "properties": {
        "type": {"const": "wechat_pay"},
        "sub_account": {
            "oneOf": [
                {"type": "object", "required": ["merchant_id"]},
                {"type": "object", "required": ["personal_id"]},
            ],
        },
    },
}

EXTRA_PAYMENT_VARIANTS.append(WECHAT_BRANCH)
