import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Get Role Detail")
@allure.title("Get role detail with non-existent ID")
@allure.severity(allure.severity_level.NORMAL)
def test_get_role_detail_not_found(ready_user_client):

    with allure.step("Prepare non-existent role ID"):
        role_id = 999999999

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"/RMS/v1/roles/{role_id}"
        )

    assert_error_response(
        response=response,
        expected_status_code=404,
        expected_result_code=404,
    )