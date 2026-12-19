import pytest
import allure
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@pytest.mark.smoke
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Logout")
@allure.title("Logout successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_logout(independent_user_client):

    with allure.step("Send POST request"):
        response = independent_user_client.post(
            "/RMS/v1/logout",
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200

    with allure.step("Validate logout response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "authentication" / "logout.json")
        except ValidationError:
            raise AssertionError("Logout response does not match its JSON schema") from None
