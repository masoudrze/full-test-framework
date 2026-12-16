import pytest
import allure

from core.data_generator import generate_title
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Missing Required Fields")
@allure.title("Define report without {field}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field",
    [
        "report_title",
        "query",
        "parameter",
        "data_source",
        "report_category",
    ],
)
def test_define_report_missing_required_field(
    ready_user_client,
    defined_report_by_client,
    field,
):

    with allure.step("Prepare valid report payload"):
        payload = {
            **defined_report_by_client["request_payload"],
            "report_title": generate_title("Report"),
        }

    with allure.step(f"Remove required field: {field}"):
        payload.pop(field)

    with allure.step("Send POST request"):
        response = ready_user_client.post(
            "/RMS/v1/reports",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )