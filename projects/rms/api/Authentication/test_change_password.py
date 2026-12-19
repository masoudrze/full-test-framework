import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR

@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Change password")
@allure.title("Change password successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_change_password(independent_user_client):

    with allure.step("Prepare test data"):
        new_password = "Aa1234567"

        payload = {
            "old_password": "Test@123456",
            "new_password": new_password,
            "confirm_new_password": new_password
        }

    with allure.step("Send POST request"):
        response = independent_user_client.post(
            "/RMS/v1/change_password",
            json=payload
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text
    with allure.step("Validate response data"):
        assert response.json()["Success"] is True

    with allure.step("Validate change password response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "authentication" / "change_password.json")
        except ValidationError:
            raise AssertionError("Change password response does not match its JSON schema") from None
