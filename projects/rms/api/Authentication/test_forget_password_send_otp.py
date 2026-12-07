import allure
import pytest


@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Forgot password")
@allure.title("Send forgot password OTP successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_forget_password_send_otp(unauthenticated_client, created_user_by_client):
    with allure.step("Send forgot password OTP request"):
        response = unauthenticated_client.post(
            "/RMS/v1/forget_password_send_otp",
            json={
                "username": created_user_by_client["user_name"],
                "mobile": created_user_by_client["mobile"],
            },
        )

    with allure.step("Validate response"):
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["Success"] is True
        assert body["EniacResultCode"] == 0
        assert "Data" in body
