import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from core.config import settings
from projects.rms.fixtures.auth import create_api_client
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Verify OTP")
@allure.title("Verify OTP successfully")
@allure.severity(allure.severity_level.BLOCKER)
def test_verify_otp(created_user_by_client):
    with allure.step("Prepare an independent client and user credentials"):
        client = create_api_client()
        username = created_user_by_client["user_name"]

    try:
        with allure.step("Log in to request an OTP"):
            login_response = client.post(
                "/RMS/v1/login",
                json={"username": username, "password": "Test@123456"},
            )
            assert login_response.status_code == 200, login_response.text
            assert login_response.json()["Success"] is True

        with allure.step("Validate login response JSON schema"):
            try:
                assert_json_schema(
                    login_response.json(),
                    SCHEMAS_DIR / "authentication" / "login.json",
                )
            except ValidationError:
                raise AssertionError("Login response does not match its JSON schema") from None

        with allure.step("Send OTP verification request"):
            response = client.post(
                "/RMS/v1/verify_otp",
                json={"username": username, "otp_string": settings.otp},
            )

        with allure.step("Validate OTP verification response"):
            assert response.status_code == 200, response.text
            body = response.json()
            assert body["Success"] is True
            assert isinstance(body["Data"]["access_token"], str)
            assert body["Data"]["access_token"].strip()

        with allure.step("Validate OTP verification response JSON schema"):
            try:
                assert_json_schema(
                    body,
                    SCHEMAS_DIR / "authentication" / "verify_otp.json",
                )
            except ValidationError:
                raise AssertionError(
                    "OTP verification response does not match its JSON schema"
                ) from None
    finally:
        client.close()
