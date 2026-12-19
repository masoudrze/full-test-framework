import allure
from jsonschema.exceptions import ValidationError
from requests import Response

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


def assert_error_response(
    response: Response,
    expected_status_code: int,
    expected_result_code: int,
) -> dict:

    with allure.step("Validate HTTP status code"):
        assert response.status_code == expected_status_code, response.text

    with allure.step("Validate error response"):
        body = response.json()

        assert isinstance(body, dict)
        assert body["Success"] is False
        assert body["EniacResultCode"] == expected_result_code

    with allure.step("Validate error response JSON schema"):
        try:
            assert_json_schema(body, SCHEMAS_DIR / "common" / "error_response.json")
        except ValidationError:
            raise AssertionError("Error response does not match its JSON schema") from None

    return body
