import pytest
import allure

@pytest.mark.api
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Change password")
@allure.title("Change password successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_change_password(independent_user_client):

    new_password = "Aa1234567"

    payload = {
        "old_password": "Test@123456",
        "new_password": new_password,
        "confirm_new_password": new_password
    }

    response = independent_user_client.post(
        "/RMS/v1/change_password",
        json=payload
    )

    assert response.status_code == 200, response.text
    assert response.json()["Success"] is True