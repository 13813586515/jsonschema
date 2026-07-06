"""
Case I (3. 高阶冲突) -- PR-B 自己的功能测试：wechat_pay 分支能正常校验通过。
"""
from jsonschema import Draft202012Validator
from jsonschema.tests.caseI_variants import payment_schema
import jsonschema.tests.caseI_branch_wechat  # noqa: F401 -- 触发分支注册


def test_wechat_pay_variant_accepted():
    instance = {
        "type": "wechat_pay",
        "wechat_account": "wx-user-001",
        "sub_account": {"merchant_id": "M123456"},
    }
    errors = list(Draft202012Validator(payment_schema()).iter_errors(instance))
    assert errors == []
