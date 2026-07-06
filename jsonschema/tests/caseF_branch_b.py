"""按 order_type 是否为 gift，切换必填字段集合。"""
from jsonschema.tests.caseF_branches import EXTRA_ALLOF_BRANCHES

B_BRANCH = {
    "if": {"properties": {"order_type": {"const": "gift"}}},
    "then": {"properties": {"gift_message": {"type": "string"}}},
    "else": {
        "properties": {
            "order_type": {"type": "string"},
            "amount": {"type": "number"},
        },
    },
}
EXTRA_ALLOF_BRANCHES.append(B_BRANCH)
