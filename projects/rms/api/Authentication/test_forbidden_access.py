import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Authorization")
@allure.story("Forbidden Access")
@allure.title("Access without required permission - {param_id}")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    "endpoint",
    [
        pytest.param("/RMS/v1/roles", id="roles"),
        pytest.param("/RMS/v1/users", id="users"),
    ],
)
def test_forbidden_access(user_with_limited_permissions, endpoint):

    with allure.step("Send request without required permission"):
        response = user_with_limited_permissions.get(endpoint)

    assert_error_response(
        response=response,
        expected_status_code=403,
        expected_result_code=403,
    )