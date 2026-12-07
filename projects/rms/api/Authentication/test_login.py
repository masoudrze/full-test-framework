import pytest
import allure


@pytest.mark.api
@pytest.mark.smoke
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Login with OTP")
@allure.title("Login with OTP successfully")
@allure.severity(allure.severity_level.BLOCKER)
def test_login_with_otp(ready_user_client):

    authorization = ready_user_client.session.headers.get(
        "Authorization", ""
    )

    assert authorization.startswith("Bearer ")
    assert authorization.removeprefix("Bearer ").strip()