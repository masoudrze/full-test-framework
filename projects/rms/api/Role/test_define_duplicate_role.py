import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Role")
@allure.story("Define Role")
@allure.title("Define role with duplicate title")
@allure.severity(allure.severity_level.NORMAL)
def test_define_duplicate_role(
    ready_user_client,
    defined_role_by_client,
):

    with allure.step("Get existing role title"):
        title = defined_role_by_client["title"]

    with allure.step("Create role with duplicate title"):
        response = ready_user_client.post(
            "/RMS/v1/roles",
            json={"title": title},
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )