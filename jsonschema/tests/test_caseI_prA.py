"""
Case I (3. 高阶冲突) -- PR-A 自己的功能测试：alipay 分支能正常校验通过。
"""
from jsonschema import Draft202012Validator
from jsonschema.tests.caseI_variants import payment_schema
import jsonschema.tests.caseI_branch_alipay  # noqa: F401 -- 触发分支注册


def test_alipay_variant_accepted():
    instance = {
        "type": "alipay",
        "alipay_account": "user@example.com",
        "alipay_id": "2088xxxxxxx",
    }
    errors = list(Draft202012Validator(payment_schema()).iter_errors(instance))
    assert errors == []
