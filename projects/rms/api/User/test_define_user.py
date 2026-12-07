import pytest
import allure
from uuid import uuid4
from core.data_generator import generate_national_code, generate_mobile



@pytest.mark.api
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Define User")
@allure.title("Define User successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_define_user(ready_user_client):

    with allure.step("Prepare test data"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            "national_code": generate_national_code(),
            "mobile": generate_mobile(),
            "user_name": f"qa_{uuid4().hex[:8]}",
            "password": "Test@123456",
            "role_ids": [1]
        }

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    with allure.step("Validate HTTP status code"):
        assert response.status_code == 201, response.text

    with allure.step("Validate response data"):
        print(response.json())