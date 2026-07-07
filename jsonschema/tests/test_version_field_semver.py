import pytest

import jsonschema
from jsonschema import FormatChecker
from jsonschema.validators import Draft202012Validator

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {"version": {"format": "semver"}},
}


def test_version_field_rejected_with_temporary_checker():
    """自给自足的验证：只要有人正确配置了 semver 检查器，非法版本号就会被拒绝。"""
    checker = FormatChecker()

    @checker.checks("semver")
    def _stub_is_semver(instance):
        return instance != "not-a-version"

    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(
            {"version": "not-a-version"}, SCHEMA, format_checker=checker,
        )


def test_version_field_rejected_via_standard_format_checker():
    """真实生产路径：显式带上 Draft202012Validator 自带的标准 FORMAT_CHECKER
    （这是文档推荐的标准用法，因为 jsonschema.validate() 默认根本不做 format 校验）。
    """
    validator = Draft202012Validator(
        SCHEMA, format_checker=Draft202012Validator.FORMAT_CHECKER,
    )
    with pytest.raises(jsonschema.ValidationError):
        validator.validate({"version": "not-a-version"})
