import pytest
import allure

from core.data_generator import generate_user_identity
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Define User")
@allure.title("Define user with duplicate username")
@allure.severity(allure.severity_level.NORMAL)
def test_define_duplicate_username(
    ready_user_client,
    created_user_by_client,
):

    with allure.step("Prepare duplicate username"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [1],
        }

        payload["user_name"] = created_user_by_client["user_name"]

    with allure.step("Send duplicate user request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )