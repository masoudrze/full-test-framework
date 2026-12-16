import pytest
import allure

from core.data_generator import generate_user_identity
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("User")
@allure.story("Invalid Data Formats")
@allure.title("Invalid user format - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        pytest.param(
            "mobile", "12345678901",
            id="mobile-invalid-prefix",
        ),
        pytest.param(
            "mobile", "0912abcdefg",
            id="mobile-alphabetic",
        ),
        pytest.param(
            "mobile", "0912@#$%123",
            id="mobile-special-characters",
        ),
        pytest.param(
            "national_code", "1234567890",
            id="national-code-invalid-checksum",
        ),
        # pytest.param(
        #     "national_code", "1111111111",
        #     id="national-code-repeated-digits",
        # ),
        pytest.param(
            "national_code", "abcdefghij",
            id="national-code-alphabetic",
        ),
        pytest.param(
            "user_name", "     ",
            id="username-whitespace",
        ),
        pytest.param(
            "password", "        ",
            id="password-whitespace",
        ),
    ],
)
def test_define_user_invalid_format(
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

    with allure.step(f"Set invalid format for {field}"):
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