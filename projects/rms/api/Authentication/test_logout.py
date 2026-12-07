import pytest
import allure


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