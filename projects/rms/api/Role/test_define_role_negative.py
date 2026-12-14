import pytest
import allure
from projects.rms.assertions.api_assertions import assert_error_response

@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Define Role")
@allure.title("Define Role with invalid data - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "payload",
    [
        pytest.param(
            {"title": ""},
            id="empty-title",
        ),
        pytest.param(
            {"title": None},
            id="null-title",
        ),
        pytest.param(
            {},
            id="missing-title",
        ),
        pytest.param(
            {"title": "   "},
            id="blank-title",
        ),
        pytest.param(
            {"title": []},
            id="invalid-title-type",
        ),
    ],
)
def test_define_role_negative(ready_user_client, payload):

    with allure.step("Send POST request with invalid data"):
        response = ready_user_client.post(
            "/RMS/v1/roles",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )