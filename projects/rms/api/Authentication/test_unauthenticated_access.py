import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Authentication")
@allure.story("Unauthenticated Access")
@allure.title("Access without authentication - {param_id}")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    "endpoint",
    [
        pytest.param("/RMS/v1/roles", id="roles"),
        pytest.param("/RMS/v1/users", id="users"),
    ],
)
def test_unauthenticated_access(unauthenticated_client, endpoint):

    with allure.step("Send GET request without authentication"):
        response = unauthenticated_client.get(endpoint)

    assert_error_response(
        response=response,
        expected_status_code=401,
        expected_result_code=401,
    )