import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Define Report")
@allure.title("Define report with duplicate title")
@allure.severity(allure.severity_level.NORMAL)
def test_define_duplicate_report(
    ready_user_client,
    defined_report_by_client,
):

    with allure.step("Prepare duplicate report"):
        payload = {
            **defined_report_by_client["request_payload"],
            "description": "تست عنوان تکراری گزارش",
        }

    with allure.step("Send duplicate report request"):
        response = ready_user_client.post(
            "/RMS/v1/reports",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )