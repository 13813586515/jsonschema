"""
既有基础设施（非任一 PR 贡献）：一个支付方式 anyOf 分支的共享注册表。

各团队在给"支付方式"这个 anyOf schema 新增一种支付方式时，都应该把自己的
分支 append 进 EXTRA_PAYMENT_VARIANTS，而不是各自维护一份 schema 拷贝。
"""

BASE_VARIANTS = [
    {
        "type": "object",
        "required": ["type", "card_number", "cvv", "expiry"],
        "properties": {"type": {"const": "credit_card"}},
    },
    {
        "type": "object",
        "required": ["type", "account_email"],
        "properties": {"type": {"const": "paypal"}},
    },
]

# 各 PR 各自往这里 append 自己新增的支付方式分支。
EXTRA_PAYMENT_VARIANTS = []


def payment_schema():
    return {"anyOf": BASE_VARIANTS + EXTRA_PAYMENT_VARIANTS}
