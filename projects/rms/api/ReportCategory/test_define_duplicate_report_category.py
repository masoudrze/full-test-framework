import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Define Report Category")
@allure.title("Define report category with duplicate title")
@allure.severity(allure.severity_level.NORMAL)
def test_define_duplicate_report_category(
    ready_user_client,
    defined_report_category_by_client,
):

    with allure.step("Prepare duplicate report category"):
        payload = {
            "report_category_title":
                defined_report_category_by_client["report_category_title"],
            "parent_category_id": None,
        }

    with allure.step("Send duplicate report category request"):
        response = ready_user_client.post(
            "/RMS/v1/report_categories",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )