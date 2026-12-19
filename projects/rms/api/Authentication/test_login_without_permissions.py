import pytest
import allure
from jsonschema.exceptions import ValidationError
from core.assertions import assert_json_schema
from core.config import settings

from projects.rms.assertions.api_assertions import assert_error_response
from projects.rms.schemas import SCHEMAS_DIR



@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Login Without Active Permissions")
@allure.title("Reject login for user without active permissions")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_without_permissions(
    unauthenticated_client,
    user_without_permissions,
):

    with allure.step("Send login request"):

        response = unauthenticated_client.post(
            "/RMS/v1/login",
            json=user_without_permissions,
        )

        assert response.status_code == 200, response.text
        assert response.json()["Success"] is True

    with allure.step("Validate login response JSON schema"):
        try:
            assert_json_schema(response.json(), SCHEMAS_DIR / "authentication" / "login.json")
        except ValidationError:
            raise AssertionError("Login response does not match its JSON schema") from None

    with allure.step("Verify OTP without active permissions"):

        response = unauthenticated_client.post(
            "/RMS/v1/verify_otp",
            json={
                "username": user_without_permissions["username"],
                "otp_string": settings.otp,
            },
        )

    body = assert_error_response(
        response=response,
        expected_status_code=403,
        expected_result_code=403,
    )

    with allure.step("Validate error message and empty data"):

        assert body["Message"] == "کاربر هیچ‌گونه مجوز فعالی ندارد."
        assert body["Data"] == {}
