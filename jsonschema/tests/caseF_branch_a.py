"""为方便复用，把 order_type 字段的校验单独拆成一层 allOf 子分支。"""
from jsonschema.tests.caseF_branches import EXTRA_ALLOF_BRANCHES

A_BRANCH = {"allOf": [{"properties": {"order_type": {"type": "string"}}}]}
EXTRA_ALLOF_BRANCHES.append(A_BRANCH)
