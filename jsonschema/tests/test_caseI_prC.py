"""
Case I (3. 高阶冲突) -- PR-C 自己的功能测试：bank_transfer 分支能正常校验通过。
"""
from jsonschema import Draft202012Validator
from jsonschema.tests.caseI_variants import payment_schema
import jsonschema.tests.caseI_branch_bank  # noqa: F401 -- 触发分支注册


def test_bank_transfer_variant_accepted():
    instance = {
        "type": "bank_transfer",
        "bank_name": "Example Bank",
        "account_number": "0001112223",
        "routing_number": "021000021",
    }
    errors = list(Draft202012Validator(payment_schema()).iter_errors(instance))
    assert errors == []
