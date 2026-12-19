import json

import pytest
from jsonschema.exceptions import SchemaError, ValidationError

from core.assertions import assert_json_schema


@pytest.fixture
def schema_path(tmp_path):
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": ["name", "details", "items"],
        "properties": {
            "name": {"type": "string"},
            "details": {
                "type": "object",
                "required": ["active"],
                "properties": {"active": {"type": "boolean"}},
            },
            "items": {"type": "array", "items": {"type": "integer"}},
        },
    }
    path = tmp_path / "schema.json"
    path.write_text(json.dumps(schema), encoding="utf-8")
    return path


def test_valid_response(schema_path):
    assert_json_schema({"name": "example", "details": {"active": True}, "items": [1]}, schema_path)


@pytest.mark.parametrize(
    "data",
    [
        {"details": {"active": True}, "items": [1]},
        {"name": 1, "details": {"active": True}, "items": [1]},
        {"name": "example", "details": {"active": "yes"}, "items": [1]},
        {"name": "example", "details": {"active": True}, "items": ["one"]},
        {"name": None, "details": {"active": True}, "items": [1]},
    ],
    ids=["missing-field", "wrong-type", "nested-object", "array-item", "unexpected-null"],
)
def test_invalid_responses(schema_path, data):
    with pytest.raises(ValidationError):
        assert_json_schema(data, schema_path)


def test_missing_schema_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        assert_json_schema({}, tmp_path / "missing.json")


def test_invalid_schema_definition(tmp_path):
    path = tmp_path / "invalid.json"
    path.write_text('{"type": "not-a-json-type"}', encoding="utf-8")
    with pytest.raises(SchemaError):
        assert_json_schema({}, path)


def test_malformed_schema_file(tmp_path):
    path = tmp_path / "malformed.json"
    path.write_text("{", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        assert_json_schema({}, path)
