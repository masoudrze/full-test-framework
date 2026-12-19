import allure
import pytest
from jsonschema.exceptions import ValidationError

from core.assertions import assert_json_schema
from core.config import settings
from projects.rms.schemas import SCHEMAS_DIR


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Forgot password")
@allure.title("Verify forgot password OTP successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_forget_password_verify_otp(unauthenticated_client, created_user_by_client):
    with allure.step("Request a forgot password OTP"):
        payload = {
            "username": created_user_by_client["user_name"],
            "mobile": created_user_by_client["mobile"],
        }
        otp_response = unauthenticated_client.post(
            "/RMS/v1/forget_password_send_otp", json=payload
        )
        assert otp_response.status_code == 200, otp_response.text
        assert otp_response.json()["Success"] is True
        assert otp_response.json()["EniacResultCode"] == 0

    with allure.step("Validate forgot password OTP response JSON schema"):
        try:
            assert_json_schema(
                otp_response.json(),
                SCHEMAS_DIR / "authentication" / "forget_password_send_otp.json",
            )
        except ValidationError:
            raise AssertionError("Forgot password OTP response does not match its JSON schema") from None

    with allure.step("Verify the forgot password OTP"):
        response = unauthenticated_client.post(
            "/RMS/v1/forget_password_verify_otp",
            json={**payload, "otp_string": settings.otp},
        )

    with allure.step("Validate response"):
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert "Data" in body

    with allure.step("Validate forgot password verification response JSON schema"):
        try:
            assert_json_schema(
                body,
                SCHEMAS_DIR / "authentication" / "forget_password_verify_otp.json",
            )
        except ValidationError:
            raise AssertionError(
                "Forgot password verification response does not match its JSON schema"
            ) from None
