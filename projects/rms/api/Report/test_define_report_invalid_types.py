import pytest
import allure

from core.data_generator import generate_title
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Report")
@allure.story("Invalid Data Types")
@allure.title("Invalid report type - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        pytest.param("report_title", [], id="title-array"),
        pytest.param("query", {}, id="query-object"),
        pytest.param("parameter", "invalid", id="parameter-string"),
        pytest.param("parameter", {}, id="parameter-object"),
        pytest.param("description", [], id="description-array"),
        pytest.param("data_source", "invalid", id="data-source-string"),
        pytest.param("report_category", [], id="category-array"),
    ],
)
def test_define_report_invalid_type(
    ready_user_client,
    defined_report_by_client,
    field,
    invalid_value,
):

    with allure.step("Prepare valid payload"):
        payload = {
            **defined_report_by_client["request_payload"],
            "report_title": generate_title("Report"),
        }

    with allure.step(f"Set invalid type for {field}"):
        payload[field] = invalid_value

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