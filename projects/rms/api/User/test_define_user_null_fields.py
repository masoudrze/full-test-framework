import pytest
import allure

from core.data_generator import generate_user_identity
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Null Value Validation")
@allure.title("Define user with null {field}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field",
    [
        "first_name",
        "last_name",
        "user_name",
        "password",
        "mobile",
        "role_ids",
    ],
)
def test_define_user_null_field(
    ready_user_client,
    field,
):

    with allure.step("Prepare valid user payload"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [1],
        }

    with allure.step(f"Set {field} to null"):
        payload[field] = None

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/users",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )