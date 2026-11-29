import json
from pathlib import Path

from jsonschema import validate


def assert_json_schema(data: dict, schema_path: Path):

    with open(schema_path, encoding="utf-8") as file:
        schema = json.load(file)

    validate(instance=data, schema=schema)