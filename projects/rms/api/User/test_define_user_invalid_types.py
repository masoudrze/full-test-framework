import pytest
import allure

from core.data_generator import generate_user_identity
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Invalid Data Types")
@allure.title("Invalid user data type - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        pytest.param(
            "first_name", [],
            id="first-name-array",
        ),
        pytest.param(
            "last_name", {},
            id="last-name-object",
        ),
        pytest.param(
            "user_name", True,
            id="username-boolean",
        ),
        pytest.param(
            "password", [],
            id="password-array",
        ),
        pytest.param(
            "mobile", {},
            id="mobile-object",
        ),
        pytest.param(
            "national_code", [],
            id="national-code-array",
        ),
        pytest.param(
            "role_ids", "1",
            id="role-ids-string",
        ),
        pytest.param(
            "role_ids", 1,
            id="role-ids-integer",
        ),
        pytest.param(
            "role_ids", ["invalid"],
            id="role-ids-invalid-item",
        ),
    ],
)
def test_define_user_invalid_type(
    ready_user_client,
    field,
    invalid_value,
):

    with allure.step("Prepare valid user payload"):
        payload = {
            "first_name": "QA",
            "last_name": "Test",
            **generate_user_identity(),
            "password": "Test@123456",
            "role_ids": [1],
        }

    with allure.step(f"Set invalid data type for {field}"):
        payload[field] = invalid_value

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