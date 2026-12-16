import pytest
import allure

from core.data_generator import generate_title
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Report Category")
@allure.story("Invalid Data Types")
@allure.title("Invalid report category type - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        pytest.param("report_category_title", [], id="title-array"),
        pytest.param("parent_category_id", "invalid", id="parent-string"),
        pytest.param("parent_category_id", {}, id="parent-object"),
    ],
)
def test_define_report_category_invalid_type(
    ready_user_client,
    field,
    invalid_value,
):

    with allure.step("Prepare valid payload"):
        payload = {
            "report_category_title": generate_title("Report-Category"),
            "parent_category_id": None,
        }

    with allure.step(f"Set invalid type for {field}"):
        payload[field] = invalid_value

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