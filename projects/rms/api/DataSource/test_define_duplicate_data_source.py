import pytest
import allure

from core.config import settings
from projects.rms.assertions.api_assertions import assert_error_response


@pytest.mark.api
@pytest.mark.negative
@allure.epic("RMS")
@allure.feature("Data Source")
@allure.story("Define Data Source")
@allure.title("Define data source with duplicate title")
@allure.severity(allure.severity_level.NORMAL)
def test_define_duplicate_data_source(
    ready_user_client,
    defined_data_source_by_client,
):

    with allure.step("Prepare duplicate data source"):
        payload = {
            "data_source_title": defined_data_source_by_client["data_source_title"],
            "ip": settings.data_source_ip,
            "port": settings.data_source_port,
            "user_name": settings.data_source_username,
            "password": settings.data_source_password,
            "service_name": settings.data_source_service_name,
        }

    with allure.step("Send duplicate data source request"):
        response = ready_user_client.post(
            "/RMS/v1/data_source",
            json=payload,
        )

    assert_error_response(
        response=response,
        expected_status_code=400,
        expected_result_code=400,
    )