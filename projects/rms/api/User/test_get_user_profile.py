import pytest
import allure


@pytest.mark.api
@allure.epic("RMS")
@allure.feature('Profile')
@allure.story("Get User Profile info")
@allure.title("Get User profile info successfully")
@allure.severity(allure.severity_level.NORMAL)
def test_get_user_profile(ready_user_client, defined_user):

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            "/RMS/v1/profile/user_profile"
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 200, response.text

    with allure.step("Validate response data"):
        body = response.json()

        assert body["Success"] is True
        assert body["EniacResultCode"] == 0

        data = body["Data"]

        assert data["first_name"] == defined_user["first_name"]
        assert data["last_name"] == defined_user["last_name"]
        assert data["national_code"] == defined_user["national_code"]
        assert data["mobile"] == defined_user["mobile"]
        assert data["user_name"] == defined_user["user_name"]

        assert isinstance(data["j_create_date"], str)
        assert data["j_create_date"].strip()

        assert "password" not in data