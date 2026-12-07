import pytest
import allure


@pytest.mark.api
@pytest.mark.smoke
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Logout")
@allure.title("Logout successfully")
def test_logout(independent_user_client):

    response = independent_user_client.post(
        "/RMS/v1/logout",
    )

    assert response.status_code == 200