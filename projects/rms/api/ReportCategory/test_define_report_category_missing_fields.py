import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Missing Required Fields")
@allure.title("Define report category without title")
@allure.severity(allure.severity_level.NORMAL)
def test_define_report_category_missing_title(ready_user_client):

    payload = {
        "parent_category_id": None,
    }

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/report_categories",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )