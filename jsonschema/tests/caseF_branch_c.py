"""收口：订单渠道只能是 web 或 app 二选一。"""
from jsonschema.tests.caseF_branches import EXTRA_ALLOF_BRANCHES

C_BRANCH = {
    "oneOf": [
        {"properties": {"channel": {"const": "web"}}},
        {"properties": {"channel": {"const": "app"}}},
    ],
}
EXTRA_ALLOF_BRANCHES.append(C_BRANCH)
