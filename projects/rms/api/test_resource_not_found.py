import pytest
import allure

from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.story("Resource Not Found")
@allure.title("Get non-existent resource - {param_id}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "endpoint, feature",
    [
        pytest.param(
            "/RMS/v1/users",
            "User",
            id="user",
        ),
        pytest.param(
            "/RMS/v1/reports",
            "Report",
            id="report",
        ),
        pytest.param(
            "/RMS/v1/report_categories",
            "Report Category",
            id="report-category",
        ),
        pytest.param(
            "/RMS/v1/data_source",
            "Data Source",
            id="data-source",
        ),
    ],
)
def test_resource_not_found(ready_user_client, endpoint, feature):

    allure.dynamic.feature(feature)

    with allure.step("Prepare non-existent resource ID"):
        resource_id = 999999999

    with allure.step("Send GET request"):
        response = ready_user_client.get(
            f"{endpoint}/{resource_id}"
        )

    assert_error_response(
        response=response,
        expected_status_code=404,
        expected_result_code=404,
    )